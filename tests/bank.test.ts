import { describe, expect, it } from 'vitest'
import { BANK, LEVELS } from '../src/bank'
import { parseBank } from '../src/bank/schema'
import { isRight } from '../src/round'
import file from '../src/questions/bank.json'

const copy = () => structuredClone(file) as { levels: unknown[]; questions: Record<string, unknown>[] }

describe('the questions', () => {
  it('cover at least 7 concepts in every unit, so a round is always possible', () => {
    for (const l of LEVELS) expect(new Set(BANK.filter((q) => q.level === l.number).map((q) => q.concept)).size).toBeGreaterThanOrEqual(7)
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
