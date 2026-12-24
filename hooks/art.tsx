// Drawing helpers: belts, a block font, gradients, bars and the heatmap.
// Each takes the resolved elements (`ui`), since those come from the surface.

export type UI = { Box: any; Text: any; Button: any }

// ---------------------------------------------------------------- color

function rgb(hex: string): [number, number, number] {
  const n = parseInt(hex.slice(1), 16)
  return [(n >> 16) & 255, (n >> 8) & 255, n & 255]
}

export function mix(a: string, b: string, t: number): string {
  const [r1, g1, b1] = rgb(a)
  const [r2, g2, b2] = rgb(b)
  const c = (x: number, y: number) => Math.round(x + (y - x) * t).toString(16).padStart(2, '0')
  return `#${c(r1, r2)}${c(g1, g2)}${c(b1, b2)}`
}

export const C = {
  dim: '#5c6370',
  faint: '#3a3f4b',
  text: '#d7dae0',
  good: '#3fd17a',
  bad: '#ff5c57',
  warn: '#f5b83d',
  gold: '#f2c94c',
  fire: '#ff7a1a',
  cyan: '#4fd6e8',
}

// ---------------------------------------------------------------- belts

export type Belt = { name: string; color: string; ink: string; glow: string; dan: number; stripes: number }

const BELTS = [
  { name: 'WHITE', color: '#e8e8e8', ink: '#1b1b1b', glow: '#ffffff' },
  { name: 'YELLOW', color: '#f2cf3a', ink: '#1b1b1b', glow: '#fff3a8' },
  { name: 'ORANGE', color: '#f2862e', ink: '#1b1b1b', glow: '#ffc38f' },
  { name: 'GREEN', color: '#35c46a', ink: '#08170e', glow: '#a5f5c2' },
  { name: 'BLUE', color: '#3d8bfd', ink: '#ffffff', glow: '#a9cdff' },
  { name: 'PURPLE', color: '#a66bf2', ink: '#ffffff', glow: '#dcc4ff' },
  { name: 'BROWN', color: '#b0703c', ink: '#ffffff', glow: '#e8bd94' },
  { name: 'BLACK', color: '#2a2a2e', ink: '#f2f2f2', glow: '#ff4b4b' },
]

/** Two levels per belt; from level 15 every level is a dan on the black belt. */
export function beltFor(level: number): Belt {
  const i = Math.min(BELTS.length - 1, Math.floor((level - 1) / 2))
  const dan = level >= 15 ? level - 14 : 0
  return { ...BELTS[i]!, dan, stripes: dan || (level - 1) % 2 }
}

/** The belt, tied: a band with a knot and two hanging ends. */
export function BeltArt({ ui, belt, width }: { ui: UI; belt: Belt; width: number }) {
  const { Box, Text } = ui
  const w = Math.max(16, Math.min(width, 44))
  const knot = Math.floor(w / 2) - 1
  const shade = mix(belt.color, '#000000', 0.35)
  const tip = belt.name === 'BLACK' ? '#d33a3a' : '#2a2a2e'
  const stripes = Math.min(belt.stripes, 6)
  const bandLeft = '▆'.repeat(knot)
  const bandRight = '▆'.repeat(w - knot - 3 - stripes - 2)
  return (
    <Box flexDirection="column">
      <Text mono>
        <Text color={belt.color}>{bandLeft}</Text>
        <Text color={shade}>▐█▌</Text>
        <Text color={belt.color}>{bandRight}</Text>
        <Text color={tip}>{'▆'.repeat(stripes ? 1 : 0)}</Text>
        <Text color={C.gold}>{'▆'.repeat(stripes)}</Text>
        <Text color={tip}>{'▆'.repeat(stripes ? 1 : 2)}</Text>
      </Text>
      <Text mono>
        {' '.repeat(knot - 1)}
        <Text color={belt.color}>▗▘</Text> <Text color={belt.color}>▝▖</Text>
      </Text>
    </Box>
  )
}

// ---------------------------------------------------------------- big type

const FONT: Record<string, [string, string, string]> = {
  '0': ['█▀█', '█ █', '▀▀▀'], '1': ['▀█ ', ' █ ', '▀▀▀'], '2': ['▀▀█', '█▀▀', '▀▀▀'],
  '3': ['▀▀█', ' ▀█', '▀▀▀'], '4': ['█ █', '▀▀█', '  ▀'], '5': ['█▀▀', '▀▀█', '▀▀▀'],
  '6': ['█▀▀', '█▀█', '▀▀▀'], '7': ['▀▀█', '  █', '  ▀'], '8': ['█▀█', '█▀█', '▀▀▀'],
  '9': ['█▀█', '▀▀█', '▀▀▀'], '+': ['   ', '▀█▀', '   '], ' ': [' ', ' ', ' '],
  A: ['█▀█', '█▀█', '▀ ▀'], C: ['█▀▀', '█  ', '▀▀▀'], D: ['█▀▄', '█ █', '▀▀ '],
  E: ['█▀▀', '█▀▀', '▀▀▀'], G: ['█▀▀', '█ █', '▀▀▀'], I: ['▀█▀', ' █ ', '▀▀▀'],
  J: ['  █', '▄ █', '▀▀▀'], L: ['█  ', '█  ', '▀▀▀'], N: ['█▀▄', '█ █', '▀ ▀'],
  O: ['█▀█', '█ █', '▀▀▀'], P: ['█▀█', '█▀▀', '▀  '], R: ['█▀█', '█▀▄', '▀ ▀'],
  S: ['█▀▀', '▀▀█', '▀▀▀'], T: ['▀█▀', ' █ ', ' ▀ '], U: ['█ █', '█ █', '▀▀▀'],
  V: ['█ █', '█ █', ' ▀ '], W: ['█ █', '█▄█', '▀ ▀'], X: ['█ █', '▄▀▄', '▀ ▀'],
  Y: ['█ █', '▀█▀', ' ▀ '], '!': ['█', '▀', '▀'], '-': ['   ', '▀▀▀', '   '],
  '.': [' ', ' ', '▀'],
}

/** Block letters, three rows tall, shaded left to right from `from` to `to`. */
export function Big({ ui, text, from, to }: { ui: UI; text: string; from: string; to: string }) {
  const { Box, Text } = ui
  const glyphs = [...text.toUpperCase()].map(ch => FONT[ch] ?? FONT[' ']!)
  const cols = glyphs.reduce((n, g) => n + g[0].length + 1, 0)
  return (
    <Box flexDirection="column">
      {[0, 1, 2].map(row => {
        let x = 0
        return (
          <Text mono>
            {glyphs.map(g => {
              const t = cols > 1 ? x / (cols - 1) : 0
              x += g[0].length + 1
              return <Text color={mix(from, to, t)}>{g[row] + ' '}</Text>
            })}
          </Text>
        )
      })}
    </Box>
  )
}

// ---------------------------------------------------------------- bars

/** A bar whose fill shades from `from` to `to`; `extra` cells at the end of the fill glow (new XP). */
export function Bar({ ui, value, max, width, from, to, extra = 0 }: {
  ui: UI; value: number; max: number; width: number; from: string; to: string; extra?: number
}) {
  const { Text } = ui
  const filled = max > 0 ? Math.round((Math.min(value, max) / max) * width) : 0
  const glow = Math.min(filled, max > 0 ? Math.max(extra > 0 ? 1 : 0, Math.round((extra / max) * width)) : 0)
  return (
    <Text mono>
      {Array.from({ length: filled }, (_, i) =>
        i >= filled - glow
          ? <Text color="#ffffff">█</Text>
          : <Text color={mix(from, to, width > 1 ? i / (width - 1) : 0)}>█</Text>)}
      <Text color={C.faint}>{'░'.repeat(width - filled)}</Text>
    </Text>
  )
}

export function Pips({ ui, done, total, on, off = C.faint, glyph = '●', empty = '○' }: {
  ui: UI; done: number; total: number; on: string; off?: string; glyph?: string; empty?: string
}) {
  const { Text } = ui
  return (
    <Text>
      <Text color={on}>{(glyph + ' ').repeat(Math.min(done, total))}</Text>
      <Text color={off}>{(empty + ' ').repeat(Math.max(0, total - done))}</Text>
    </Text>
  )
}

// ---------------------------------------------------------------- heatmap

const HEAT = ['#262b33', '#0e4429', '#006d32', '#26a641', '#39d353']

function heatColor(n: number | null): string {
  if (n === null) return '#16191e'
  return HEAT[n === 0 ? 0 : n === 1 ? 1 : n <= 3 ? 2 : n <= 5 ? 3 : 4]!
}

/** GitHub-style: a column per week, Monday at the top. */
export function Heatmap({ ui, heat, months }: { ui: UI; heat: (number | null)[]; months: [number, string][] }) {
  const { Box, Text } = ui
  const weeks = Math.ceil(heat.length / 7)
  const labels = ['M', ' ', 'W', ' ', 'F', ' ', 'S']
  let header = ''
  for (const [week, name] of months) {
    if (header.length <= week * 2) header = header.padEnd(week * 2) + name
  }
  return (
    <Box flexDirection="column">
      <Text mono color={C.dim}>{'  ' + header}</Text>
      {labels.map((label, d) => (
        <Text mono>
          <Text color={C.dim}>{label} </Text>
          {Array.from({ length: weeks }, (_, w) => <Text color={heatColor(heat[w * 7 + d] ?? null)}>■ </Text>)}
        </Text>
      ))}
      <Text mono color={C.dim}>
        {'  less '}
        {HEAT.map(c => <Text color={c}>■ </Text>)}
        more
      </Text>
    </Box>
  )
}

// ---------------------------------------------------------------- bits

export function lessonName(lesson: string): string {
  return lesson.replace(/^t?\d+_/, '').replace(/_/g, ' ')
}

export function duration(seconds: number): string {
  return seconds < 60 ? `${seconds}s` : `${Math.floor(seconds / 60)}m ${String(seconds % 60).padStart(2, '0')}s`
}

/** A label on a colored chip. */
export function Chip({ ui, label, bg, fg }: { ui: UI; label: string; bg: string; fg: string }) {
  const { Text } = ui
  return <Text backgroundColor={bg} color={fg} bold>{` ${label} `}</Text>
}
