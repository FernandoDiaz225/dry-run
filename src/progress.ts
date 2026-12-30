import { z } from 'zod'
import { type Best, type History, beats, total } from './round'

/**
 * What is kept online and in backups: a list of finished rounds. Scores, mastery and unlocked units are never stored
 * on their own. They are worked out from the list, so two phones can be combined by joining their lists, in any order,
 * any number of times.
 */
const roundLog = z.object({
  id: z.string(), at: z.number(), /** 0 is a review round. */
  level: z.int().min(0), ms: z.number(),
  /** q: question id. c: "level/concept". */
  items: z.array(z.object({ q: z.string(), c: z.string(), s: z.union([z.literal(0), z.literal(1), z.literal(2)]) })),
})
export const progressSchema = z.object({
  log: z.array(roundLog),
  /** Rounds from this moment or earlier were erased. */
  erasedAt: z.number(),
})
export type RoundLog = z.infer<typeof roundLog>
export type Progress = z.infer<typeof progressSchema>

const byTime = (a: { at: number; id: string }, b: { at: number; id: string }) => a.at - b.at || (a.id < b.id ? -1 : a.id > b.id ? 1 : 0)

/** Combines two phones. The order does not matter, and doing it twice changes nothing. */
export function merge(a: Progress, b: Progress): Progress {
  const erasedAt = Math.max(a.erasedAt, b.erasedAt)
  const log = [...new Map([...a.log, ...b.log].map((x) => [x.id, x])).values()].filter((x) => x.at > erasedAt).sort(byTime)
  return { log, erasedAt }
}

const NOTHING: Progress = { log: [], erasedAt: 0 }
export const same = (a: Progress, b: Progress) => JSON.stringify(merge(a, NOTHING)) === JSON.stringify(merge(b, NOTHING))

export interface Derived extends History { best: Record<number, Best>; goodRounds: Record<number, number> }

/** Replays the finished rounds. */
export function replay(log: readonly RoundLog[]): Derived {
  const d: Derived = { concepts: {}, asked: {}, rounds: {}, best: {}, goodRounds: {} }
  ;[...log].sort(byTime).forEach((round, i) => {
    const mine: Best = { score: total(round.items.map((x) => x.s)), ms: round.ms }
    d.rounds[round.level] = (d.rounds[round.level] ?? 0) + 1
    if (mine.score >= 10) d.goodRounds[round.level] = (d.goodRounds[round.level] ?? 0) + 1
    if (beats(mine, d.best[round.level])) d.best[round.level] = mine
    for (const { q, c, s } of round.items) {
      ;(d.concepts[c] ??= []).push({ s, r: i + 1, at: round.at })
      ;(d.asked[c] ??= []).push(q)
    }
  })
  return d
}
