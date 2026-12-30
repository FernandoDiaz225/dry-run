import { describe, expect, it } from 'vitest'
import { BANK, LEVELS } from '../src/bank'
import { parseBank } from '../src/bank/schema'
import { isRight } from '../src/round'
import file from '../src/questions/bank.json'

const copy = () => structuredClone(file) as { levels: unknown[]; questions: Record<string, unknown>[] }

describe('the questions', () => {
  it('fill two different rounds in every unit, with at least 2 on each concept', () => {
    for (const l of LEVELS) {
      const mine = BANK.filter((q) => q.level === l.number)
      expect(mine.length, l.unit).toBeGreaterThanOrEqual(12)
      for (const c of Object.keys(l.concepts)) expect(mine.filter((q) => q.concept === c).length, `${l.unit} ${c}`).toBeGreaterThanOrEqual(l.track === 'course' ? 2 : 1)
    }
  })
  it('have a lesson for every concept of the course, short enough for a phone', () => {
    for (const l of LEVELS) if (l.track === 'course') {
      expect(Object.keys(l.lessons).sort(), l.unit).toEqual(Object.keys(l.concepts).sort())
      for (const x of Object.values(l.lessons)) expect(x.text.length).toBeLessThanOrEqual(330)
    }
  })
  it('follow the course: 0.1 comes first, and 1.1 sits between 1 and 2', () => {
    const units = LEVELS.filter((l) => l.track === 'course').map((l) => l.unit.split(' ')[1]!.split('.').map(Number))
    expect(units).toEqual(units.toSorted((a, b) => a[0]! - b[0]! || (a[1] ?? 0) - (b[1] ?? 0)))
    expect(units[0]).toEqual([0, 1])
  })
  it('keep the numbers that saved progress uses', () => {
    const number = (unit: string) => LEVELS.find((l) => l.unit === unit)!.number
    expect([number('Unit 1'), number('Unit 12'), number('Interview 1'), number('Interview 9')]).toEqual([1, 12, 13, 21])
  })
  it('accept their own answers and nothing else', () => {
    for (const q of BANK) {
      expect(isRight(q, q.answer)).toBe(true)
      expect(isRight(q, [])).toBe(false)
      if ('options' in q) expect([0, 1, 2, 3].filter((i) => isRight(q, [i]))).toEqual(q.answer)
      // The lines are never shown in an order that already works.
      if (q.kind === 'order') expect(isRight(q, q.lines.map((_, i) => i))).toBe(false)
    }
  })
  it('do not give the answer away by being the longest option', () => {
    for (const q of BANK) if (q.kind === 'choice') {
      const right = q.options[q.answer[0]!]!.length
      expect(right, q.id).toBeLessThanOrEqual(Math.max(...q.options.filter((_, i) => i !== q.answer[0]).map((o) => o.length)) + 9)
    }
  })
  it('do not repeat a question', () => {
    const shown = BANK.map((q) => JSON.stringify([q.question, 'code' in q ? q.code : '', q.kind === 'order' ? q.lines : '', q.figure]))
    expect(new Set(shown).size).toBe(BANK.length)
  })
})

describe('a broken file', () => {
  it.each([
    ['a missing hint', (b: ReturnType<typeof copy>) => { delete b.questions[0]!.hint }],
    ['two equal options', (b: ReturnType<typeof copy>) => { b.questions[0]!.options = ['1', '1', '2', '3'] }],
    ['an answer that is not there', (b: ReturnType<typeof copy>) => { b.questions[0]!.answer = [4] }],
    ['a repeated id', (b: ReturnType<typeof copy>) => { b.questions.push(b.questions[0]!) }],
    ['an unknown concept', (b: ReturnType<typeof copy>) => { b.questions[0]!.concept = 'nope' }],
    ['an unexpected field', (b: ReturnType<typeof copy>) => { b.questions[0]!.extra = 1 }],
  ])('with %s is refused', (_, spoil) => { const b = copy(); spoil(b); expect(() => parseBank(b)).toThrow() })
})
