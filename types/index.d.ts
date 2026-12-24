export type LessonStats = {
  lesson: string
  mode: 'dsa' | 'torch'
  total: number
  due: number
  mastered: number
  learning: number
}

export type Stats = {
  level: number
  title: string
  into: number
  span: number
  xp: number
  streak: number
  best_streak: number
  today_done: number
  goal: number
  due: { dsa: number; torch: number }
  new: { dsa: number; torch: number }
  due_tomorrow: number
  retention_30d: number | null
  reviews_30d: number
  learned: number
  mastered: number
  days: { day: string; done: number; retention: number | null }[]
  heat: (number | null)[]
  recent: { id: string; name: string; lesson: string; rating: 'easy' | 'good' | 'hard' | 'again'; day: string; xp: number | null; due_in: number }[]
  heat_start: string
  heat_months: [number, string][]
  catalog: { name: string; why: string }[]
  lessons: LessonStats[]
  clean_run: number
  achievements: { name: string; day: string; why: string }[]
  current: { id: string; name: string; title: string; kind: string; attempts: number } | null
}

export type Passed = {
  name: string
  title_card: string
  rating: 'easy' | 'good' | 'hard'
  kind: 'new' | 'review' | 'practice'
  attempts: number
  xp_gained: number
  xp: number
  into: number
  span: number
  level: number
  old_level: number
  leveled_up: boolean
  next_in_days: number | null
  streak: number
  today_done: number
  goal: number
  seconds: number
  achievements: string[]
}

/** What a /drill run showed, drawn as a card in its output row. */
export type Card =
  | { kind: 'pass'; r: Passed }
  | { kind: 'fail'; name: string; report: string; attempts: number }
  | { kind: 'giveup'; name: string; solution: string; xp_gained: number }
  | { kind: 'caught_up'; mode: string; due_tomorrow: number }

declare module 'claude-code' {
  interface PluginState {
    'drill-dojo': {
      stats: Shaped<Stats | null>
      /** Cards by the output text they belong to, newest last. */
      cards: Shaped<[string, Card][]>
      /** Skill tree sections the person opened; null until they toggle one. */
      open: Shaped<string[] | null>
    }
  }
}
