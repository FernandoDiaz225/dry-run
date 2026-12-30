import file from '../questions/bank.json'
import { parseBank } from './schema'

const parsed = parseBank(file)
export const BANK = parsed.questions
export const LEVELS = parsed.levels
export const BY_ID: ReadonlyMap<string, (typeof BANK)[number]> = new Map(BANK.map((q) => [q.id, q]))
const BY_NUMBER = new Map(LEVELS.map((l) => [l.number, l]))
/** Level 0 is a review round, which mixes every unit, so it has no unit. */
export const levelOf = (number: number) => BY_NUMBER.get(number)
export const unitName = (number: number) => levelOf(number)?.unit
/** The course unit that has to be passed first. */
export const unitBefore = (number: number) => LEVELS[LEVELS.findIndex((l) => l.number === number) - 1]
/** The short explanation of "level/concept". Interview sets have none. */
export const lessonOf = (key: string) => {
  const [level, concept] = key.split('/')
  return levelOf(Number(level))?.lessons[concept!]
}
/** "level/concept" -> its label */
export const conceptName = (key: string) => {
  const [level, concept] = key.split('/')
  return levelOf(Number(level))?.concepts[concept!]
}
