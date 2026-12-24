import { atom, read, update } from 'claude-code'
import type { EngineInterface as Engine, Register } from 'claude-code'

import type { Card, Passed, Stats } from '../types'
import { BeltArt, Big, Bar, C, Chip, Heatmap, Pips, beltFor, duration, lessonName, mix } from './art'
import type { UI } from './art'

// Set from the plugin's options (/config) each time the module loads.
let DSA = ''
let PYTHON = 'python3'
let EDITOR: string[] = ['nano']
const PANE = 'drill-dojo'

const stats = atom({ plugin: 'drill-dojo', key: 'stats' } as const, null, { shape: 'stats-3' })
const cards = atom({ plugin: 'drill-dojo', key: 'cards' } as const, [], { shape: 'cards-1' })
const openSections = atom({ plugin: 'drill-dojo', key: 'open' } as const, null, { shape: 'open-1' })

const HELP = [
  '/drill            next card (reviews that are due come first)',
  '/drill torch      PyTorch mode',
  '/drill random     a random lesson (due reviews still come first)',
  '/drill 09         a card from lesson 09 (or t04, or a name like two_sum)',
  '/drill giveup     show the solution (the card comes back tomorrow)',
  '/drill skip       put the current card down (snoozed for today)',
  '/drill stats      open the dojo pane',
].join('\n')

const SECTIONS: [string, RegExp][] = [
  ['SYNTAX', /^0[1-8]_/],
  ['PATTERNS', /^(09|1[0-5])_/],
  ['TREES & GRAPHS', /^(1[6-9]|20)_/],
  ['ADVANCED', /^2[1-3]_/],
  ['PYTORCH', /^t\d/],
]

type Json = Record<string, any>

// ---------------------------------------------------------------- talking to drill.py

async function drill($: Engine, args: string[]): Promise<Json> {
  if (!DSA) {
    throw new Error('Set the lessons folder first: /config, then drill-dojo, lessons_dir = the absolute path of your clone\'s dsa folder')
  }
  const ran = await $.process.run([PYTHON, 'drill.py', 'json', ...args], { cwd: DSA, timeoutMs: 330_000 })
  const last = ran.stdout.trim().split('\n').pop() ?? ''
  if (ran.exitCode !== 0 || !last.startsWith('{')) {
    throw new Error(ran.stderr.trim().split('\n').slice(-4).join('\n') || 'drill.py failed')
  }
  return JSON.parse(last)
}

async function refresh($: Engine): Promise<Stats> {
  const fresh = (await drill($, ['stats'])) as Stats
  await update($, stats, () => fresh)
  return fresh
}

/** Remember the card for an output text, so its row can be drawn as that card. */
async function remember($: Engine, text: string, card: Card): Promise<string> {
  await update($, cards, list => [...list.filter(([t]) => t !== text), [text, card] as [string, Card]].slice(-40))
  return text
}

// ---------------------------------------------------------------- the plain text (what the model reads)

function passedText(r: Json): string {
  const gap = r.next_in_days ? `, next review in ${r.next_in_days} day(s)` : ''
  const how = r.rating === 'easy' ? 'easy, first try' : r.rating === 'good' ? 'first try' : 'passed after retries'
  const lines = [`✅ ${r.kind === 'review' ? 'review' : r.kind === 'new' ? 'new card' : 'practice'} ${r.name}: ${how}, +${r.xp_gained} XP${gap}.`,
    `Streak ${r.streak} days, ${r.today_done}/${r.goal} today, ${r.seconds}s.`]
  if (r.leveled_up) lines.push(`Level up: level ${r.level}.`)
  for (const badge of r.achievements ?? []) lines.push(`Achievement: ${badge}.`)
  return lines.join('\n')
}

async function runDrill($: Engine, args: string[]): Promise<string> {
  const card = await drill($, ['start', ...args])
  if (card.status === 'caught_up') {
    const s = await read($, stats)
    return remember($, `All caught up in ${card.mode} mode. Nothing is due.`,
      { kind: 'caught_up', mode: card.mode, due_tomorrow: s?.due_tomorrow ?? 0 })
  }

  const edited = await $.process.run([...EDITOR, card.path], { terminal: true })
  if (edited.exitCode !== 0) return `nano exited with code ${edited.exitCode}. Your file is kept: ${card.path}`

  const r = await drill($, ['grade'])
  if (r.status === 'unchanged') {
    return `Backed out of ${r.name}, so it's snoozed for today. /drill deals another.`
  }
  if (r.status === 'failed') {
    const text = `❌ ${r.name}: attempt ${r.attempts} didn't pass.\n${r.report}`
    return remember($, text, { kind: 'fail', name: r.name, report: r.report, attempts: r.attempts })
  }
  if (r.leveled_up) $.ui.toast(`🥋 Level ${r.level}: ${beltFor(r.level).name} belt`)
  for (const badge of r.achievements ?? []) $.ui.toast(`🏆 ${badge}`)
  return remember($, passedText(r), { kind: 'pass', r: r as Passed })
}

// ---------------------------------------------------------------- result cards

function PassCard({ ui, r, width }: { ui: UI; r: Passed; width: number }) {
  const { Box, Text } = ui
  const belt = beltFor(r.level)
  const oldBelt = beltFor(r.old_level)
  const clean = r.rating !== 'hard'
  const barWidth = Math.max(10, Math.min(30, width - 24))
  return (
    <Box flexDirection="column" borderStyle="round" borderColor={clean ? C.good : C.warn} paddingX={1}>
      <Text>
        <Chip ui={ui} label={r.rating === 'easy' ? '⚡ EASY' : clean ? '✓ FIRST TRY' : '✓ GOT THERE'} bg={clean ? C.good : C.warn} fg="#0b0f14" />
        <Text> </Text>
        <Chip ui={ui} label={r.kind === 'review' ? '↻ REVIEW' : r.kind === 'new' ? '✦ NEW' : '◇ PRACTICE'} bg="#2b3040" fg={r.kind === 'new' ? C.gold : C.cyan} />
        <Text bold color={C.text}>  {r.name}</Text>
        <Text color={C.dim}>  ·  {r.title_card.replace(/^\S+ - /, '').toLowerCase()}</Text>
      </Text>
      <Box marginTop={1}>
        <Big ui={ui} text={`+${r.xp_gained} XP`} from={clean ? C.good : C.warn} to={C.cyan} />
      </Box>
      {r.leveled_up && belt.name !== oldBelt.name && (
        <Box flexDirection="column" marginTop={1}>
          <Text bold color={belt.glow}>★ PROMOTED: {belt.name} BELT ★</Text>
          <BeltArt ui={ui} belt={belt} width={barWidth + 12} />
        </Box>
      )}
      {r.leveled_up && belt.name === oldBelt.name && (
        <Text bold color={belt.glow}>★ LEVEL UP: Lv {r.level} ★</Text>
      )}
      <Text>
        <Chip ui={ui} label={`${belt.name}${belt.dan ? ` ${belt.dan} DAN` : ''}`} bg={belt.color} fg={belt.ink} />
        <Text color={C.dim}> Lv {r.level} </Text>
        <Bar ui={ui} value={r.into} max={r.span} width={barWidth} from={mix(belt.color, '#000000', 0.2)} to={belt.glow} extra={r.leveled_up ? 0 : r.xp_gained} />
        <Text color={C.dim}> {r.into}/{r.span}</Text>
      </Text>
      <Text>
        {r.next_in_days
          ? <Text color={C.cyan}>↻ back in {r.next_in_days} day{r.next_in_days === 1 ? '' : 's'}</Text>
          : <Text color={C.dim}>↻ extra practice</Text>}
        <Text color={C.faint}>   │   </Text>
        <Text color={C.fire}>🔥 {r.streak}</Text>
        <Text color={C.faint}>   │   </Text>
        <Pips ui={ui} done={r.today_done} total={r.goal} on={C.gold} />
        <Text color={C.faint}>  │   </Text>
        <Text color={C.dim}>⏱ {duration(r.seconds)}</Text>
      </Text>
      {r.achievements.map(a => (
        <Text>
          <Chip ui={ui} label="🏆 UNLOCKED" bg={C.gold} fg="#1b1b1b" />
          <Text bold color={C.gold}> {a}</Text>
        </Text>
      ))}
      <Text color={C.dim}>/drill for the next one</Text>
    </Box>
  )
}

function FailCard({ ui, card }: { ui: UI; card: Extract<Card, { kind: 'fail' }> }) {
  const { Box, Text } = ui
  return (
    <Box flexDirection="column" borderStyle="round" borderColor={C.bad} paddingX={1}>
      <Text>
        <Chip ui={ui} label="✗ NOT YET" bg={C.bad} fg="#ffffff" />
        <Text bold color={C.text}>  {card.name}</Text>
        <Text color={C.dim}>   attempt </Text>
        <Pips ui={ui} done={card.attempts} total={Math.max(3, card.attempts)} on={C.bad} glyph="✗" empty="·" />
      </Text>
      <Box marginTop={1} flexDirection="column">
        {card.report.split('\n').map(line => (
          <Text mono color={line.includes('✅') ? C.good : line.includes('❌') ? C.bad : line.trim().startsWith('got:') ? C.warn : C.text}>
            {line}
          </Text>
        ))}
      </Box>
      <Text color={C.dim}>
        {'\n'}<Text color={C.cyan}>/drill</Text> try again (your code is kept)  ·  <Text color={C.cyan}>/drill giveup</Text> see a solution  ·  ask Claude for a hint
      </Text>
    </Box>
  )
}

function GiveUpCard({ ui, card }: { ui: UI; card: Extract<Card, { kind: 'giveup' }> }) {
  const { Box, Text } = ui
  return (
    <Box flexDirection="column" borderStyle="round" borderColor={C.warn} paddingX={1}>
      <Text>
        <Chip ui={ui} label="💀 TAPPED OUT" bg={C.warn} fg="#1b1b1b" />
        <Text bold color={C.text}>  {card.name}</Text>
        <Text color={C.dim}>   back tomorrow  ·  +{card.xp_gained} XP for showing up</Text>
      </Text>
      <Box marginTop={1} flexDirection="column" backgroundColor="#1a1d23" paddingX={1}>
        {card.solution.split('\n').map(line => <Text mono color="#c9d1d9">{line || ' '}</Text>)}
      </Box>
      <Text color={C.dim}>Read it, close it, and write it from memory tomorrow.</Text>
    </Box>
  )
}

function CaughtUpCard({ ui, card }: { ui: UI; card: Extract<Card, { kind: 'caught_up' }> }) {
  const { Box, Text } = ui
  return (
    <Box flexDirection="column" borderStyle="round" borderColor={C.cyan} paddingX={1}>
      <Text bold color={C.cyan}>☯  ALL CAUGHT UP</Text>
      <Text color={C.text}>Nothing due in {card.mode} mode. {card.due_tomorrow} card{card.due_tomorrow === 1 ? '' : 's'} due tomorrow.</Text>
      <Text color={C.dim}>Pick a lesson for extra practice: /drill 09, /drill random, /drill torch t04</Text>
    </Box>
  )
}

// ---------------------------------------------------------------- the pane

function Tile({ ui, value, label, color, width }: { ui: UI; value: string; label: string; color: string; width: number }) {
  const { Box, Text } = ui
  return (
    <Box flexDirection="column" borderStyle="round" borderColor={mix(color, '#000000', 0.45)} paddingX={1} width={width}>
      <Text bold color={color}>{value}</Text>
      <Text color={C.dim}>{label}</Text>
    </Box>
  )
}

function Section({ ui, name, lessons, width, isOpen, hotkey, onToggle }: {
  ui: UI; name: string; lessons: Stats['lessons']; width: number; isOpen: boolean; hotkey: string; onToggle: () => void
}) {
  const { Box, Text, Button } = ui
  const total = lessons.reduce((n, l) => n + l.total, 0)
  const mastered = lessons.reduce((n, l) => n + l.mastered, 0)
  const learning = lessons.reduce((n, l) => n + l.learning, 0)
  const due = lessons.reduce((n, l) => n + l.due, 0)
  const bar = Math.max(8, Math.min(24, width - 30))
  const m = Math.round((mastered / total) * bar)
  const l = Math.max(learning ? 1 : 0, Math.round((learning / total) * bar))
  const nameWidth = Math.min(22, width - 12)
  return (
    <Box flexDirection="column">
      <Button key={`section-${hotkey}`} plain hotkey={hotkey} onPress={onToggle}>
      <Text mono>
        <Text color={isOpen ? C.text : C.dim} bold>{(isOpen ? '▾ ' : '▸ ') + name.padEnd(15)}</Text>
        <Text color={C.good}>{'█'.repeat(m)}</Text>
        <Text color={C.warn}>{'▓'.repeat(Math.min(l, bar - m))}</Text>
        <Text color={C.faint}>{'░'.repeat(Math.max(0, bar - m - l))}</Text>
        <Text color={C.dim}> {mastered + learning}/{total}</Text>
        {due > 0 && <Text color={C.warn}> ◆{due}</Text>}
      </Text>
      </Button>
      {isOpen && lessons.map(lesson => (
        <Text mono>
          <Text color={C.dim}>{'   ' + lessonName(lesson.lesson).slice(0, nameWidth).padEnd(nameWidth)} </Text>
          <Text color={C.good}>{'■'.repeat(lesson.mastered)}</Text>
          <Text color={C.warn}>{'■'.repeat(lesson.learning)}</Text>
          <Text color={C.faint}>{'■'.repeat(lesson.total - lesson.mastered - lesson.learning)}</Text>
          {lesson.due > 0 && <Text color={C.warn}> {lesson.due} due</Text>}
        </Text>
      ))}
    </Box>
  )
}

const RATED = {
  easy: ['⚡', C.good], good: ['✓', C.good], hard: ['✓', C.warn], again: ['✗', C.bad],
} as const

function Dojo({ ui, s, width, opened, onOpen }: {
  ui: UI; s: Stats; width: number; opened: string[] | null; onOpen: (sections: string[]) => void
}) {
  const { Box, Text } = ui
  const belt = beltFor(s.level)
  const due = s.due.dsa + s.due.torch
  const wide = width >= 56
  const tileWidth = Math.floor((width - (wide ? 3 : 1)) / (wide ? 4 : 2))
  const grouped = SECTIONS.map(([name, re]) => [name, s.lessons.filter(l => re.test(l.lesson))] as const)
  const auto = grouped.find(([, ls]) => ls.some(l => l.due > 0))
    ?? grouped.find(([, ls]) => ls.some(l => l.mastered + l.learning > 0 && l.mastered < l.total))
    ?? grouped[0]!
  const isOpen = (name: string) => (opened ?? [auto[0]]).includes(name)
  const toggle = (name: string) => {
    const now = opened ?? [auto[0]]
    onOpen(now.includes(name) ? now.filter(n => n !== name) : [...now, name])
  }
  const nameWidth = Math.max(10, Math.min(18, width - 26))
  const earned = new Set(s.achievements.map(a => a.name))
  const locked = s.catalog.filter(a => !earned.has(a.name) && a.name !== 'Mastered ...')

  return (
    <Box flexDirection="column" gap="sm">
      <Box flexDirection="column">
        <Big ui={ui} text="DOJO" from={belt.color} to={belt.glow} />
        <Text>
          <Chip ui={ui} label={`${belt.name} BELT${belt.dan ? ` · ${belt.dan} DAN` : ''}`} bg={belt.color} fg={belt.ink} />
          <Text color={C.text} bold> Lv {s.level}</Text>
          <Text color={C.dim}> · {s.title} · {s.xp} XP</Text>
        </Text>
        <BeltArt ui={ui} belt={belt} width={Math.min(width, 40)} />
        <Text>
          <Bar ui={ui} value={s.into} max={s.span} width={Math.max(10, Math.min(28, width - 16))} from={mix(belt.color, '#000000', 0.2)} to={belt.glow} />
          <Text color={C.dim}> {s.span - s.into} XP to Lv {s.level + 1}</Text>
        </Text>
      </Box>

      <Box flexDirection="row" flexWrap="wrap" columnGap={1}>
        <Tile ui={ui} width={tileWidth} value={`🔥 ${s.streak}`} label={`streak · best ${s.best_streak}`} color={s.streak ? C.fire : C.dim} />
        <Tile ui={ui} width={tileWidth} value={`${Math.min(s.today_done, s.goal)}/${s.goal}`} label="today" color={s.today_done >= s.goal ? C.good : C.gold} />
        <Tile ui={ui} width={tileWidth} value={`${due}`} label={`due · ${s.due_tomorrow} tmrw`} color={due ? C.warn : C.good} />
        <Tile ui={ui} width={tileWidth} value={s.retention_30d === null ? '—' : `${Math.round(s.retention_30d * 100)}%`} label="recall · 30d" color={C.cyan} />
      </Box>

      <Heatmap ui={ui} heat={s.heat} months={s.heat_months} />

      <Box flexDirection="column">
        <Text bold color={C.text}>SKILL TREE <Text color={C.dim}>■ mastered ■ learning ■ new · 1-5 open/close</Text></Text>
        {grouped.map(([name, ls], i) => (
          <Section ui={ui} name={name} lessons={ls} width={width} isOpen={isOpen(name)}
            hotkey={String(i + 1)} onToggle={() => toggle(name)} />
        ))}
      </Box>

      {s.recent.length > 0 && (
        <Box flexDirection="column">
          <Text bold color={C.text}>RECENT</Text>
          {s.recent.map(r => {
            const [icon, color] = RATED[r.rating]
            const back = r.due_in <= 0 ? 'due now' : r.due_in === 1 ? 'back tmrw' : `back in ${r.due_in}d`
            return (
              <Text mono>
                <Text color={color}>{icon} </Text>
                <Text color={C.text}>{r.name.slice(0, nameWidth).padEnd(nameWidth)} </Text>
                <Text color={C.dim}>{lessonName(r.lesson).slice(0, 14).padEnd(14)} </Text>
                <Text color={r.due_in <= 0 ? C.warn : C.cyan}>{back}</Text>
              </Text>
            )
          })}
        </Box>
      )}

      <Box flexDirection="column">
        <Text bold color={C.text}>TROPHIES <Text color={C.dim}>{earned.size} earned</Text></Text>
        <Box flexDirection="row" flexWrap="wrap" columnGap={1}>
          {s.achievements.map(a => <Chip ui={ui} label={`★ ${a.name}`} bg={C.gold} fg="#1b1b1b" />)}
        </Box>
        {locked.slice(0, 2).map(a => <Text color={C.dim}>🔒 {a.name} · {a.why}</Text>)}
      </Box>

      {s.current
        ? <Text><Text color={belt.glow}>▶ </Text><Text color={C.text}>{s.current.name}</Text><Text color={C.dim}> in progress{s.current.attempts ? `, ${s.current.attempts} failed` : ''} · /drill</Text></Text>
        : <Text color={C.dim}>▶ /drill to start{due ? ` · ${due} waiting` : ''}</Text>}
    </Box>
  )
}

// ---------------------------------------------------------------- hooks

export const register: Register = (on, options) => {
  DSA = String(options.lessons_dir ?? '').trim().replace(/\/+$/, '')
  PYTHON = String(options.python ?? '').trim() || 'python3'
  const editor = String(options.editor ?? '').trim() || 'nano'
  // drill.nanorc styles GNU nano; any other editor runs as is
  EDITOR = /(^|\/)nano$/.test(editor) ? [editor, '--rcfile', DSA + '/drill.nanorc'] : editor.split(/\s+/)

  on('session.start', async ($, e, next) => {
    await $.command.register({
      name: 'drill',
      description: 'Spaced-repetition coding drill in nano (try /drill help)',
      argumentHint: '[torch] [random | lesson] | giveup | skip | stats',
      isTerminalOnly: true,
    })
    $.ui.status(undefined) // the band above the prompt shows this now
    try {
      await refresh($)
    } catch (error) {
      $.ui.toast('drill-dojo: ' + String(error).slice(0, 120))
    }
    return next(e)
  })

  on('command.run', { command: 'drill' }, async ($, e) => {
    const args = e.args.trim().split(/\s+/).filter(Boolean)
    const verb = args[0] ?? ''
    let text: string
    try {
      if (verb === 'help') {
        text = HELP
      } else if (verb === 'stats') {
        await $.ui.open({ id: PANE, title: 'Dojo' })
        text = 'Dojo pane opened.'
      } else if (verb === 'giveup') {
        const r = await drill($, ['giveup'])
        text = r.status === 'none'
          ? 'No drill in progress.'
          : await remember($, `Gave up on ${r.name}. One solution:\n\n${r.solution}`,
            { kind: 'giveup', name: r.name, solution: r.solution, xp_gained: r.xp_gained })
      } else if (verb === 'skip') {
        const r = await drill($, ['skip'])
        text = r.status === 'none' ? 'No drill in progress.' : `Put ${r.name} down. /drill for another.`
      } else {
        void $.ui.open({ id: PANE, title: 'Dojo' })
        text = await runDrill($, args)
      }
      await refresh($)
    } catch (error) {
      text = `drill-dojo hit an error:\n${String(error)}`
    }
    return { text }
  })

  // /drill's output rows, drawn as cards
  on('ui.render', { component: 'CommandOutput' }, async ($, e, next) => {
    if (e.props.command !== 'drill') return next(e)
    const found = (await read($, cards)).find(([text]) => text === e.props.text)
    if (!found) return next(e)
    const ui = $.ui.resolve(e)
    const width = Math.min(72, e.viewport?.columns ?? 80)
    const card = found[1]
    if (card.kind === 'pass') return <PassCard ui={ui} r={card.r} width={width} />
    if (card.kind === 'fail') return <FailCard ui={ui} card={card} />
    if (card.kind === 'giveup') return <GiveUpCard ui={ui} card={card} />
    return <CaughtUpCard ui={ui} card={card} />
  })

  // one-line HUD above the prompt
  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    const s = await read($, stats)
    if (e.props.hasSurvey || !s) return next(e)
    const ui = $.ui.resolve(e)
    const { Text } = ui
    const belt = beltFor(s.level)
    const due = s.due.dsa + s.due.torch
    const roomy = e.props.bodyColumns >= 70
    return (
      <Text wrap="truncate-end">
        <Chip ui={ui} label={`🥋 ${belt.name}`} bg={belt.color} fg={belt.ink} />
        <Text color={C.text} bold> Lv {s.level} </Text>
        <Bar ui={ui} value={s.into} max={s.span} width={roomy ? 12 : 6} from={mix(belt.color, '#000000', 0.2)} to={belt.glow} />
        <Text color={C.faint}>  │  </Text>
        <Text color={s.streak ? C.fire : C.dim}>🔥 {s.streak}</Text>
        <Text color={C.faint}>  │  </Text>
        <Pips ui={ui} done={s.today_done} total={s.goal} on={C.gold} />
        <Text color={C.faint}> │  </Text>
        <Text color={due ? C.warn : C.good}>{due ? `◆ ${due} due` : '✓ clear'}</Text>
        {roomy && s.current && <Text color={C.dim}>{'  │  ▶ '}{s.current.name}</Text>}
      </Text>
    )
  })

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const ui = $.ui.resolve(e)
    const s = await read($, stats)
    if (!s) return <ui.Text color={C.dim}>Loading your dojo...</ui.Text>
    const opened = await read($, openSections)
    return <Dojo ui={ui} s={s} width={Math.max(30, e.props.bodyColumns)} opened={opened}
      onOpen={sections => update($, openSections, () => sections)} />
  })
}
