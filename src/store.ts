import { createContext, useContext } from 'react'
import type { Question } from './bank/schema'
import { type Derived, type Progress, type RoundLog, merge, progressSchema, replay, same } from './progress'
import { type Best, type Round, type Score, beats, isComplete, isRight, keyOf, scoreAnswer, total } from './round'
import type { Sync } from './sync'
import type { ThemeChoice } from './theme'

export type Tab = 'play' | 'progress' | 'code'
export interface Result { level: number; ids: string[]; scores: Score[]; ms: number; isBest: boolean; best: Best }
export interface Settings { theme: ThemeChoice; size: 'normal' | 'large' | 'largest'; font: 'standard' | 'easy'; unlockAll: boolean }
/** concepts, asked, rounds, best and goodRounds are always worked out from the log. */
export interface State extends Derived {
  tab: Tab
  view: 'home' | 'round' | 'result'
  round: Round | null
  result: Result | null
  /** Every finished round, oldest first. */
  log: RoundLog[]
  erasedAt: number
  search: string
  filter: 'all' | 'needsWork' | 'oneClean' | 'mastered' | 'untested'
  settings: Settings
}

export const INITIAL: State = {
  tab: 'play', view: 'home', round: null, result: null, log: [], erasedAt: 0, ...replay([]), search: '', filter: 'all',
  settings: { theme: 'auto', size: 'normal', font: 'standard', unlockAll: false },
}

export type Action =
  | { do: 'tab'; tab: Tab }
  | { do: 'home' } | { do: 'pause' } | { do: 'resume' } | { do: 'hint' } | { do: 'discard' } | { do: 'erase'; at: number }
  | { do: 'start'; round: Round }
  /** Choose an option or a line. */
  | { do: 'pick'; at: number }
  /** Add a line to the end of the order, or take it out again. */
  | { do: 'place'; line: number }
  | { do: 'check'; question: Question }
  | { do: 'next'; questions: Question[]; id: string; at: number }
  | { do: 'merge'; progress: Progress }
  | { do: 'tick'; ms: number }
  | { do: 'find'; search?: string; filter?: State['filter'] }
  | { do: 'set'; change: Partial<Settings> }
  | { do: 'restore'; state: State }

export const progressOf = (s: Pick<State, 'log' | 'erasedAt'>): Progress => ({ log: s.log, erasedAt: s.erasedAt })

const patch = (s: State, change: Partial<Round>): State => (s.round ? { ...s, round: { ...s.round, ...change } } : s)

export function reduce(s: State, a: Action): State {
  const r = s.round
  switch (a.do) {
    case 'tab': return patch({ ...s, tab: a.tab }, a.tab === s.tab ? {} : { paused: true })
    case 'home': return patch({ ...s, view: 'home' }, { paused: true })
    case 'pause': return patch(s, { paused: true })
    case 'resume': return patch({ ...s, tab: 'play', view: 'round' }, { paused: false })
    case 'hint': return patch(s, { hint: true })
    case 'discard': return { ...s, round: null, view: 'home' }
    case 'erase': return { ...INITIAL, settings: s.settings, erasedAt: a.at }
    case 'merge': {
      const merged = merge(progressOf(s), a.progress)
      return same(merged, progressOf(s)) ? s : { ...s, ...merged, ...replay(merged.log) }
    }
    case 'start': return { ...s, tab: 'play', view: 'round', round: a.round, result: null }
    case 'pick': return r?.checked ? s : patch(s, { picked: [a.at] })
    case 'place':
      if (!r || r.checked) return s
      return patch(s, { picked: r.picked.includes(a.line) ? r.picked.filter((x) => x !== a.line) : [...r.picked, a.line] })
    case 'check':
      if (!r || r.checked || !isComplete(a.question, r.picked)) return s
      return patch(s, { checked: true, scores: [...r.scores, scoreAnswer(isRight(a.question, r.picked), r.hint)] })
    case 'next': {
      if (!r?.checked) return s
      if (r.index + 1 < r.ids.length) return patch(s, { index: r.index + 1, picked: [], hint: false, checked: false })
      const mine: Best = { score: total(r.scores), ms: r.elapsedMs }
      const isBest = beats(mine, s.best[r.level])
      const best = isBest ? mine : s.best[r.level]!
      const items = a.questions.map((q, i) => ({ q: q.id, c: keyOf(q), s: r.scores[i]! }))
      const log = [...s.log, { id: a.id, at: a.at, level: r.level, ms: r.elapsedMs, items }]
      return {
        ...s, view: 'result', round: null, log, ...replay(log),
        result: { level: r.level, ids: r.ids, scores: r.scores, ms: mine.ms, isBest, best },
      }
    }
    case 'tick': return r && !r.paused && !r.checked ? patch(s, { elapsedMs: r.elapsedMs + a.ms }) : s
    case 'find': return { ...s, search: a.search ?? s.search, filter: a.filter ?? s.filter }
    case 'set': return { ...s, settings: { ...s.settings, ...a.change } }
    case 'restore': return a.state
  }
}

export const isOpen = (s: State, level: number) => level === 1 || s.settings.unlockAll || (s.goodRounds[level - 1] ?? 0) >= 2

/** Turns anything that was saved into a state the app can use. */
export function repair(saved: unknown, knownIds: ReadonlySet<string>): State {
  if (typeof saved !== 'object' || saved === null) return INITIAL
  const s: State = { ...INITIAL, ...(saved as Partial<State>) }
  s.settings = { ...INITIAL.settings, ...s.settings }
  const parsed = progressSchema.safeParse(progressOf(s))
  const progress = parsed.success ? parsed.data : progressOf(INITIAL)
  Object.assign(s, progress, replay(progress.log))
  // Questions can change between versions. A round that uses one that is gone cannot go on.
  const known = (x: { ids: string[] } | null | undefined) => !!x && x.ids.every((id) => knownIds.has(id))
  if (!known(s.round) || !Array.isArray(s.round?.picked)) s.round = null
  if (!known(s.result)) s.result = null
  if ((s.view === 'round' && !s.round) || (s.view === 'result' && !s.result)) s.view = 'home'
  return patch(s, { paused: true })
}

export interface Toast { text: string; label?: string; run?: () => void; stay?: boolean }
export interface AppContext {
  s: State
  act: (a: Action) => void
  /** Starts a round. */
  start: (level: number) => void
  toast: (t: Toast) => void
  sync: Sync
}
export const Ctx = createContext<AppContext>(null!)
export const useApp = () => useContext(Ctx)
