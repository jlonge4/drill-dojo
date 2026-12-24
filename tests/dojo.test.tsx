import { expect, test } from 'claude-code/testing'

// What drill.py printed for a real (throwaway) progress file.
const STATS = {"level": 1, "title": "Hello Worlder", "into": 67, "span": 100, "xp": 67, "streak": 1, "best_streak": 1, "today_done": 2, "goal": 5, "due": {"dsa": 0, "torch": 0}, "new": {"dsa": 112, "torch": 38}, "due_tomorrow": 0, "retention_30d": null, "reviews_30d": 0, "learned": 2, "mastered": 0, "recent": [{"id": "01_list_comprehensions:only_evens", "name": "only_evens", "rating": "easy", "day": "2026-12-24", "xp": 22, "due": "2026-12-28", "lesson": "01_list_comprehensions", "due_in": 4}, {"id": "01_list_comprehensions:double_all", "name": "double_all", "rating": "easy", "day": "2026-12-24", "xp": 45, "due": "2026-12-28", "lesson": "01_list_comprehensions", "due_in": 4}], "days": [{"day": "2026-12-11", "done": 0, "retention": null}, {"day": "2026-12-12", "done": 0, "retention": null}, {"day": "2026-12-13", "done": 0, "retention": null}, {"day": "2026-12-14", "done": 0, "retention": null}, {"day": "2026-12-15", "done": 0, "retention": null}, {"day": "2026-12-16", "done": 0, "retention": null}, {"day": "2026-12-17", "done": 0, "retention": null}, {"day": "2026-12-18", "done": 0, "retention": null}, {"day": "2026-12-19", "done": 0, "retention": null}, {"day": "2026-12-20", "done": 0, "retention": null}, {"day": "2026-12-21", "done": 0, "retention": null}, {"day": "2026-12-22", "done": 0, "retention": null}, {"day": "2026-12-23", "done": 0, "retention": null}, {"day": "2026-12-24", "done": 2, "retention": null}], "heat": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, null, null, null], "heat_start": "2026-10-05", "lessons": [{"lesson": "01_list_comprehensions", "mode": "dsa", "total": 6, "due": 0, "mastered": 0, "learning": 2}, {"lesson": "02_dictionaries", "mode": "dsa", "total": 6, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "03_sets_and_tuples", "mode": "dsa", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "04_strings_and_slicing", "mode": "dsa", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "05_sorting_and_lambdas", "mode": "dsa", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "06_handy_builtins", "mode": "dsa", "total": 6, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "07_generators", "mode": "dsa", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "08_classes", "mode": "dsa", "total": 3, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "09_hash_maps", "mode": "dsa", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "10_two_pointers", "mode": "dsa", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "11_sliding_window", "mode": "dsa", "total": 4, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "12_stacks_and_queues", "mode": "dsa", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "13_binary_search", "mode": "dsa", "total": 4, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "14_recursion", "mode": "dsa", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "15_linked_lists", "mode": "dsa", "total": 6, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "16_tree_dfs", "mode": "dsa", "total": 7, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "17_tree_bfs", "mode": "dsa", "total": 4, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "18_graph_dfs", "mode": "dsa", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "19_graph_bfs", "mode": "dsa", "total": 4, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "20_grids", "mode": "dsa", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "21_heaps", "mode": "dsa", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "22_backtracking", "mode": "dsa", "total": 4, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "23_dynamic_programming", "mode": "dsa", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "t01_tensor_basics", "mode": "torch", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "t02_softmax_and_losses", "mode": "torch", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "t03_llm_layers", "mode": "torch", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "t04_attention", "mode": "torch", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "t05_rope", "mode": "torch", "total": 4, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "t06_kv_cache_and_decoding", "mode": "torch", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "t07_dynamo", "mode": "torch", "total": 5, "due": 0, "mastered": 0, "learning": 0}, {"lesson": "t08_fx_and_autograd", "mode": "torch", "total": 4, "due": 0, "mastered": 0, "learning": 0}], "heat_months": [[0, "Oct"], [4, "Nov"], [9, "Dec"]], "catalog": [{"name": "First Blood", "why": "pass your first drill"}, {"name": "Torch Bearer", "why": "pass a PyTorch drill"}, {"name": "Comeback Kid", "why": "pass a card you once gave up on"}, {"name": "On Fire", "why": "3-day streak"}, {"name": "Week Warrior", "why": "7-day streak"}, {"name": "Unstoppable", "why": "30-day streak"}, {"name": "Clean Sheet", "why": "10 first-try passes in a row"}, {"name": "Goal Getter", "why": "do 5 drills in a day"}, {"name": "Mastered ...", "why": "every card in a lesson at 21+ days"}], "clean_run": 2, "achievements": [{"name": "First Blood", "day": "2026-12-24", "why": "pass your first drill"}], "current": null}

const PASSED = {
  status: 'passed', name: 'two_sum', report: '  ✅ two_sum', rating: 'good', kind: 'new', attempts: 0,
  title_card: '09 - HASH MAP PATTERNS', xp_gained: 22, xp: 322, into: 22, span: 300, level: 3, old_level: 2,
  leveled_up: true, next_in_days: 1, due: '2026-12-26', streak: 2, today_done: 3, goal: 5, seconds: 95,
  achievements: ['On Fire'], title: 'Dict Whisperer',
}

const OPTS = { options: { lessons_dir: '/lessons/dsa', python: 'python3', editor: 'nano' } }

const SITE = { scroll: { offset: 0, bodyRows: 30 }, view: {} }

function engine(on: any, ran: string[][]) {
  on('command.register', () => ({ value: { command: 'drill' } }))
  on('ui.open', () => ({ value: { isPlaced: true } }))
  on('ui.status', () => ({ value: undefined }))
  on('ui.toast', () => ({ value: undefined }))
  on('session.start', (_: unknown, e: any) => ({ cwd: e.cwd }))
  on('process.run', (_: unknown, e: any) => {
    ran.push(e.argv)
    const verb = e.argv[3]
    const out = verb === 'start' ? { id: '09_hash_maps:two_sum', path: '/tmp/x.py', kind: 'new' }
      : verb === 'grade' ? PASSED : STATS
    const stdout = String(e.argv[0]).endsWith('nano') ? '' : JSON.stringify(out) + '\n'
    return { value: { exitCode: 0, stdout, stderr: '', isStdoutTruncated: false, isStderrTruncated: false } }
  })
}

test('the pane draws the belt, tiles, heatmap and skill tree', OPTS, async ($, on) => {
  const ran: string[][] = []
  engine(on, ran)
  await $.session.start({ cwd: '/', surface: 'terminal', isInteractive: true })
  expect(ran[0]?.slice(-2)).toEqual(['json', 'stats'])

  for (const surface of ['terminal', 'desktop'] as const) {
    const ui = await $.ui.mount({
      plugin: 'drill-dojo', component: 'Pane', requestId: 'drill-dojo', surface,
      props: { title: 'Dojo', isFocused: false, bodyColumns: 60, placement: 'dock', ...SITE },
    })
    expect(await ui.find({ type: 'Text', text: /WHITE BELT/ })).toBeTruthy()
    expect(await ui.find({ type: 'Text', text: /SKILL TREE/ })).toBeTruthy()
    expect(await ui.find({ type: 'Text', text: /First Blood/ })).toBeTruthy()
    expect(await ui.find({ type: 'Text', text: /less/ })).toBeTruthy()
    expect(await ui.find({ type: 'Text', text: /hash maps/ })).toBeFalsy()
    await ui.press({ key: 'section-2' })
    expect(await ui.find({ type: 'Text', text: /hash maps/ })).toBeTruthy()
    await ui.press({ key: 'section-2' })
    expect(await ui.find({ type: 'Text', text: /hash maps/ })).toBeFalsy()
    await ui.unmount()
  }
})

test('a passed drill is drawn as a card, and the band shows the HUD', OPTS, async ($, on) => {
  const ran: string[][] = []
  engine(on, ran)
  await $.session.start({ cwd: '/', surface: 'terminal', isInteractive: true })
  const out = await $.command.run({ command: 'drill', args: '' } as any)
  expect(ran.find(argv => String(argv[0]).endsWith('nano'))).toEqual(['nano', '--rcfile', '/lessons/dsa/drill.nanorc', '/tmp/x.py'])
  expect(out.text).toContain('new card two_sum: first try, +22 XP')

  const card = await $.ui.mount({
    plugin: 'drill-dojo', component: 'CommandOutput', requestId: 'm1', surface: 'terminal',
    props: { command: 'drill', args: '', text: out.text ?? '', isErrored: false },
  })
  expect(await card.find({ type: 'Text', text: /FIRST TRY/ })).toBeTruthy()
  expect(await card.find({ type: 'Text', text: /NEW/ })).toBeTruthy()
  expect(await card.find({ type: 'Text', text: /PROMOTED: YELLOW BELT/ })).toBeTruthy()
  expect(await card.find({ type: 'Text', text: /On Fire/ })).toBeTruthy()
  await card.unmount()

  const band = await $.ui.mount({
    plugin: 'drill-dojo', component: 'AbovePrompt', requestId: 'band', surface: 'terminal',
    props: { hasSurvey: false, isCollapsed: false, isWorking: false, maxRows: 10, bodyColumns: 100, ...SITE },
  })
  expect(await band.find({ type: 'Text', text: /Lv 1/ })).toBeTruthy()
  await band.unmount()
})

test('/drill help lists the commands', OPTS, async ($, on) => {
  const ran: string[][] = []
  engine(on, ran)
  const out = await $.command.run({ command: 'drill', args: 'help' } as any)
  expect(out.text).toContain('/drill giveup')
})

test('without a lessons folder it says how to set one', async ($, on) => {
  const ran: string[][] = []
  engine(on, ran)
  const out = await $.command.run({ command: 'drill', args: '' } as any)
  expect(out.text).toContain('lessons_dir')
  expect(ran.length).toBe(0)
})
