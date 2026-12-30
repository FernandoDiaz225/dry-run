import file from '../questions/bank.json'
import { parseBank } from './schema'

const parsed = parseBank(file)
export const BANK = parsed.questions
export const LEVELS = parsed.levels
export const BY_ID: ReadonlyMap<string, (typeof BANK)[number]> = new Map(BANK.map((q) => [q.id, q]))
/** "level/concept" -> its label */
export const conceptName = (key: string) => {
  const [level, concept] = key.split('/')
  return LEVELS[Number(level) - 1]?.concepts[concept!]
}
