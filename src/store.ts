import { createContext, useContext } from 'react'
import { BY_ID, lessonOf, levelOf, unitBefore } from './bank'
import { type Question, sameOrder } from './bank/schema'
import { type Derived, type Progress, type RoundLog, merge, progressSchema, replay, same } from './progress'
import { type Best, type Round, type Score, beats, isComplete, isRight, keyOf, scoreAnswer, total } from './round'
import type { Sync } from './sync'
import type { ThemeChoice } from './theme'

export type Tab = 'play' | 'progress' | 'review'
export type Track = 'course' | 'interview'
/** One Pomodoro: minutes of focus made of rounds of 7, then a break. */
export interface Focus { ms: number; /** When it last ran. */ at: number; /** While on a break: when the break ends. */ breakUntil: number }
export const BREAK_MS = 5 * 60_000
/** A Pomodoro left alone this long starts over. */
const STALE_MS = 60 * 60_000
export interface Result { level: number; ids: string[]; scores: Score[]; ms: number; isBest: boolean; best: Best }
export interface Settings { theme: ThemeChoice; size: 'normal' | 'large' | 'largest'; font: 'standard' | 'easy'; unlockAll: boolean; /** Minutes of focus. 0 is off. */ pomodoro: 0 | 10 | 20 | 25 }
/** concepts, asked, rounds, best and goodRounds are always worked out from the log. */
export interface State extends Derived {
  tab: Tab
  track: Track
  focus: Focus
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
  tab: 'play', track: 'course', focus: { ms: 0, at: 0, breakUntil: 0 }, view: 'home', round: null, result: null, log: [], erasedAt: 0, ...replay([]), search: '', filter: 'all',
  settings: { theme: 'auto', size: 'normal', font: 'standard', unlockAll: false, pomodoro: 20 },
}

export type Action =
  | { do: 'tab'; tab: Tab }
  | { do: 'home' } | { do: 'pause' } | { do: 'resume' } | { do: 'hint' } | { do: 'discard' } | { do: 'erase'; at: number }
  | { do: 'start'; round: Round }
  /** The lesson on screen was read. */
  | { do: 'read'; key: string }
  /** Choose an option or a line. */
  | { do: 'pick'; at: number }
  /** Add a line to the end of the order, or take it out again. */
  | { do: 'place'; line: number }
  | { do: 'check'; question: Question }
  | { do: 'next'; questions: Question[]; id: string; at: number }
  | { do: 'merge'; progress: Progress }
  | { do: 'tick'; ms: number; at: number }
  | { do: 'track'; track: Track }
  | { do: 'break'; until: number }
  | { do: 'find'; search?: string; filter?: State['filter'] }
  | { do: 'set'; change: Partial<Settings> }
  | { do: 'restore'; state: State }

export const progressOf = (s: Pick<State, 'log' | 'erasedAt'>): Progress => ({ log: s.log, erasedAt: s.erasedAt })

/** The lesson to show before the current question: only for a concept that was never asked before. */
export function lessonNow(s: State): string | null {
  const q = s.round && BY_ID.get(s.round.ids[s.round.index]!)
  if (!q) return null
  const key = keyOf(q)
  return lessonOf(key) && !s.concepts[key] && !s.round!.read?.includes(key) ? key : null
}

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
    case 'start': return { ...s, focus: { ...s.focus, breakUntil: 0 }, tab: 'play', view: 'round', round: a.round, result: null }
    case 'read': return patch(s, { read: [...(r?.read ?? []), a.key] })
    // An option that was already wrong cannot be picked again.
    case 'pick': return r?.checked || r?.tried?.includes(a.at) ? s : patch(s, { picked: [a.at] })
    case 'place':
      if (!r || r.checked) return s
      return patch(s, { picked: r.picked.includes(a.line) ? r.picked.filter((x) => x !== a.line) : [...r.picked, a.line] })
    case 'check': {
      if (!r || r.checked || !isComplete(a.question, r.picked) || (r.tried && sameOrder(r.tried, r.picked))) return s
      const right = isRight(a.question, r.picked)
      // Trial and error: a first miss shows the hint and leaves one more try.
      if (!right && !r.tried) return patch(s, { tried: r.picked, picked: a.question.kind === 'order' ? r.picked : [], hint: true })
      return patch(s, { checked: true, scores: [...r.scores, scoreAnswer(right, r.hint)] })
    }
    case 'next': {
      if (!r?.checked) return s
      if (r.index + 1 < r.ids.length) return patch(s, { index: r.index + 1, picked: [], hint: false, tried: undefined, checked: false })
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
    case 'tick': {
      if (!r || r.paused) return s
      // Reading the answer is study time too, so the Pomodoro runs on while the round's clock is stopped.
      const focus = { ...s.focus, ms: (a.at - s.focus.at > STALE_MS ? 0 : s.focus.ms) + a.ms, at: a.at }
      return patch({ ...s, focus }, r.checked || lessonNow(s) ? {} : { elapsedMs: r.elapsedMs + a.ms })
    }
    case 'track': return { ...s, track: a.track }
    // until 0 skips or ends the break.
    case 'break': return { ...s, view: 'home', focus: { ms: 0, at: 0, breakUntil: a.until } }
    case 'find': return { ...s, search: a.search ?? s.search, filter: a.filter ?? s.filter }
    case 'set': return { ...s, settings: { ...s.settings, ...a.change } }
    case 'restore': return a.state
  }
}

/** Concepts of a unit answered right at least once with no hint. Once earned it stays, so a unit never locks again. */
export const gotOnce = (s: State, level: number) => Object.keys(levelOf(level)!.concepts).filter((c) => s.concepts[`${level}/${c}`]?.some((a) => a.s === 2)).length

/** Two rounds of 10 or more, and no concept left that was never right. Bigger units therefore take longer. */
export const passed = (s: State, level: number) => (s.goodRounds[level] ?? 0) >= 2 && gotOnce(s, level) === Object.keys(levelOf(level)!.concepts).length

/** Interview sets are always open. Course units open one after another. One that was played stays open, also if new units were added before it. */
export function isOpen(s: State, level: number) {
  const before = unitBefore(level)
  return !before || levelOf(level)?.track === 'interview' || s.settings.unlockAll || !!s.rounds[level] || passed(s, before.number)
}

export const focusDone = (s: State) => s.settings.pomodoro > 0 && s.focus.ms >= s.settings.pomodoro * 60_000

/** Turns anything that was saved into a state the app can use. */
export function repair(saved: unknown, knownIds: ReadonlySet<string>): State {
  if (typeof saved !== 'object' || saved === null) return INITIAL
  const s: State = { ...INITIAL, ...(saved as Partial<State>) }
  s.settings = { ...INITIAL.settings, ...s.settings }
  s.focus = { ...INITIAL.focus, ...s.focus }
  if (!['play', 'progress', 'review'].includes(s.tab)) s.tab = 'play'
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
