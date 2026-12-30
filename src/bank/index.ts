import file from '../questions/bank.json'
import { parseBank } from './schema'

const parsed = parseBank(file)
export const BANK = parsed.questions
export const LEVELS = parsed.levels
export const BY_ID: ReadonlyMap<string, (typeof BANK)[number]> = new Map(BANK.map((q) => [q.id, q]))
/** The name of a round's unit. Level 0 is a review round, which mixes every unit. */
export const unitName = (level: number) => LEVELS[level - 1]?.unit
/** "level/concept" -> its label */
export const conceptName = (key: string) => {
  const [level, concept] = key.split('/')
  return LEVELS[Number(level) - 1]?.concepts[concept!]
}
