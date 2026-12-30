import type { Question } from './bank/schema'
import { sameOrder } from './bank/schema'

export const ROUND_QUESTIONS = 7

export type Score = 0 | 1 | 2
/** One scored answer: the score and the number of the round it came from. */
export interface Attempt { s: Score; r: number; /** When, in milliseconds. */ at?: number }

/** The level number of a review round, which takes concepts from everywhere. */
export const REVIEW = 0

export interface Round {
  level: number
  ids: string[]
  /** For each question, the order its options are shown in. Not used by the kinds without options. */
  optionOrder: number[][]
  index: number
  /** The option or line tapped, or for "put in order" every line so far. */
  picked: number[]
  hint: boolean
  /** The first answer, when it was wrong. There is one more try, for 1 point. */
  tried?: number[] | undefined
  /** Lessons read in this round, as "level/concept". */
  read?: string[]
  checked: boolean
  scores: Score[]
  elapsedMs: number
  paused: boolean
}

export interface Best { score: number; ms: number }
export type Status = 'untested' | 'needsWork' | 'oneClean' | 'mastered'

/** What the round builder needs to know about the player. */
export interface History {
  /** "level/concept" -> attempts, oldest first */
  concepts: Record<string, Attempt[]>
  /** "level/concept" -> every question id asked, oldest first */
  asked: Record<string, string[]>
  /** Finished rounds per level */
  rounds: Record<number, number>
}

export const keyOf = (q: Pick<Question, 'level' | 'concept'>) => `${q.level}/${q.concept}`

export function shuffle<X>(items: readonly X[], random = Math.random): X[] {
  const out = [...items]
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(random() * (i + 1))
    ;[out[i], out[j]] = [out[j]!, out[i]!]
  }
  return out
}

export const isRight = (q: Question, picked: readonly number[]) => (q.kind === 'order' ? q.valid : [q.answer]).some((a) => sameOrder(a, picked))
export const isComplete = (q: Question, picked: readonly number[]) => picked.length === q.answer.length

export const scoreAnswer = (right: boolean, hint: boolean): Score => (right ? (hint ? 1 : 2) : 0)
export const total = (scores: readonly number[]) => scores.reduce((n, s) => n + s, 0)

/** Higher score wins. Ties go to the faster time. */
export const beats = (a: Best, b: Best | undefined) => !b || a.score > b.score || (a.score === b.score && a.ms < b.ms)

/** Mastered after two clean rounds, where every answer on the concept scored 2. Any lower score starts the count over. */
export function conceptStatus(attempts: readonly Attempt[] = []): Status {
  if (!attempts.length) return 'untested'
  const lastMiss = attempts.findLast((a) => a.s < 2)?.r ?? -1
  const cleanRounds = new Set(attempts.filter((a) => a.r > lastMiss).map((a) => a.r)).size
  return cleanRounds >= 2 ? 'mastered' : cleanRounds === 1 ? 'oneClean' : 'needsWork'
}

export function groupByConcept(bank: readonly Question[]) {
  const groups = new Map<string, Question[]>()
  for (const q of bank) groups.set(keyOf(q), [...(groups.get(keyOf(q)) ?? []), q])
  return groups
}

/**
 * Picks the concepts for a round. In a unit with fewer than 7, some come up twice with different questions.
 *   First round of a unit: its own concepts, in the order they are taught.
 *   Later rounds: 2 flex from this unit or earlier ones, 1 mastered concept from an earlier unit, the rest core.
 * Core: untested in the order they are taught, then concepts one clean score away, then whatever was seen longest ago.
 * Flex: concepts last scored 0 or 1, this level's own first, then oldest miss first. Empty flex and review places go to core.
 */
export function pickConcepts(bank: readonly Question[], level: number, openLevels: readonly number[], h: History, random = Math.random): string[] {
  const groups = groupByConcept(bank)
  const taught = [...groups.keys()]
  const all = shuffle(taught, random)
  // The bank is in the order of the course.
  const order = [...new Set(bank.map((q) => q.level))]
  const place = (n: number) => order.indexOf(n)
  const levelOf = (key: string) => Number(key.split('/')[0])
  const status = (key: string) => conceptStatus(h.concepts[key])
  const lastSeen = (key: string) => h.concepts[key]?.at(-1)?.r ?? -1
  const oldestFirst = (a: string, b: string) => lastSeen(a) - lastSeen(b)
  const chosen: string[] = []
  /** Takes up to n concepts that are in the round fewer than `times` times and still have a question left. */
  const take = (from: string[], n: number, times = 1) => {
    for (const key of from) {
      const already = chosen.filter((k) => k === key).length
      if (n > 0 && already < Math.min(times, groups.get(key)!.length)) { chosen.push(key); n-- }
    }
  }

  const mine = all.filter((key) => levelOf(key) === level)
  const core = [
    ...taught.filter((key) => levelOf(key) === level && status(key) === 'untested'),
    ...mine.filter((key) => status(key) === 'oneClean').sort(oldestFirst),
    ...mine.filter((key) => status(key) === 'mastered' || status(key) === 'needsWork').sort(oldestFirst),
  ]
  if (h.rounds[level]) {
    const flexLevels = openLevels.filter((n) => place(n) <= place(level))
    // Take flex and review first, so core cannot use up a concept they need.
    take(all.filter((key) => flexLevels.includes(levelOf(key)) && status(key) === 'needsWork').sort((a, b) => Number(levelOf(b) === level) - Number(levelOf(a) === level) || oldestFirst(a, b)), 2)
    take(all.filter((key) => place(levelOf(key)) < place(level) && status(key) === 'mastered').sort(oldestFirst), 1)
  }
  for (let times = 1; chosen.length < ROUND_QUESTIONS && times <= ROUND_QUESTIONS; times++) take(core, ROUND_QUESTIONS - chosen.length, times)
  return chosen
}

/**
 * The next question for a concept. It takes the template asked least, then the version asked least, so the same
 * code with other numbers only comes up once every other template has been used. The very first one is an easy one.
 */
export function pickQuestion(questions: readonly Question[], asked: readonly string[] = [], random = Math.random): Question {
  if (!asked.length) {
    const easy = Math.min(...questions.map((q) => q.difficulty))
    questions = questions.filter((q) => q.difficulty === easy)
  }
  const familyOf = new Map(questions.map((q) => [q.id, q.family]))
  const least = <X>(items: readonly X[], count: (x: X) => number) => {
    const low = Math.min(...items.map(count))
    return items.filter((x) => count(x) === low)
  }
  const families = least([...new Set(questions.map((q) => q.family))], (f) => asked.filter((id) => familyOf.get(id) === f).length)
  const last = familyOf.get(asked.findLast((id) => familyOf.has(id)) ?? '')
  const other = families.filter((f) => f !== last)
  const family = shuffle(other.length ? other : families, random)[0]
  return shuffle(least(questions.filter((q) => q.family === family), (q) => asked.filter((id) => id === q.id).length), random)[0]!
}

const DAY = 86_400_000
/** Days until a concept is due again: 1 after the first clean answer, then 3, 7, 21 and 60. A miss is due right away. */
const GAPS = [0, 1, 3, 7, 21, 60]

/** When a concept should come back. Each clean answer in a row makes the wait longer. */
export function dueAt(attempts: readonly Attempt[]) {
  const clean = attempts.length - 1 - attempts.findLastIndex((a) => a.s < 2)
  return (attempts.at(-1)?.at ?? 0) + GAPS[Math.min(clean, GAPS.length - 1)]! * DAY
}

/** Everything played so far, in the order it should be reviewed: misses first, oldest first, then by due date. */
export function reviewOrder(concepts: History['concepts'], now: number) {
  const missed = toPractice(concepts)
  const rest = Object.keys(concepts).filter((key) => !missed.includes(key)).sort((a, b) => dueAt(concepts[a]!) - dueAt(concepts[b]!))
  return { missed, due: rest.filter((key) => dueAt(concepts[key]!) <= now), later: rest.filter((key) => dueAt(concepts[key]!) > now) }
}

/** Seven concepts. Early on, when fewer were played, the first ones come up twice. */
const again = (keys: string[]) => [...keys, ...keys].slice(0, ROUND_QUESTIONS)

/** Seven questions, in the order the concepts are taught. A review starts with the easier ones. A round gets one "put the lines in order" when a concept has one to spare. */
export function newRound(bank: readonly Question[], level: number, openLevels: readonly number[], h: History, now = Date.now(), random = Math.random): Round {
  const groups = groupByConcept(bank)
  const { missed, due, later } = reviewOrder(h.concepts, now)
  const keys = level === REVIEW
    ? again([...missed, ...due, ...later].filter((key) => groups.has(key)))
    : pickConcepts(bank, level, openLevels, h, random)
  const picked: Question[] = []
  for (const key of shuffle(keys, random)) {
    // When a concept comes up twice, what was picked a moment ago counts as asked.
    const now = picked.filter((q) => keyOf(q) === key)
    picked.push(pickQuestion(groups.get(key)!.filter((q) => !now.includes(q)), [...(h.asked[key] ?? []), ...now.map((q) => q.id)], random))
  }
  if (!picked.some((q) => q.kind === 'order')) {
    const fresh = (q: Question) => q.kind === 'order' && !h.asked[keyOf(q)]?.includes(q.id)
    const at = picked.findIndex((q) => groups.get(keyOf(q))!.some(fresh))
    if (at >= 0) picked[at] = groups.get(keyOf(picked[at]!))!.find(fresh)!
  }
  const taught = [...groups.keys()]
  const spot = (q: Question) => (level === REVIEW ? 0 : taught.indexOf(keyOf(q)))
  const chosen = picked.toSorted((a, b) => spot(a) - spot(b) || a.difficulty - b.difficulty)
  return {
    level, ids: chosen.map((q) => q.id), optionOrder: chosen.map(() => shuffle([0, 1, 2, 3], random)),
    index: 0, picked: [], hint: false, checked: false, scores: [], elapsedMs: 0, paused: false,
  }
}

/** Concepts whose last answer was a miss or needed a hint, oldest first. */
export const toPractice = (concepts: History['concepts']) =>
  Object.keys(concepts).filter((key) => conceptStatus(concepts[key]) === 'needsWork').sort((a, b) => concepts[a]!.at(-1)!.r - concepts[b]!.at(-1)!.r)

export function clock(ms: number) {
  const s = Math.floor(Math.max(0, ms) / 1000)
  const h = Math.floor(s / 3600)
  const mm = Math.floor((s % 3600) / 60)
  return `${h ? `${h}:${String(mm).padStart(2, '0')}` : mm}:${String(s % 60).padStart(2, '0')}`
}

/** Lowercase with accents removed, so searches match either way. */
export const fold = (s: string) => s.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase()
