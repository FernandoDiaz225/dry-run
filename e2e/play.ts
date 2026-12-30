import { readFileSync } from 'node:fs'
import { type Page, expect } from '@playwright/test'
import type { Question } from '../src/bank/schema'

const BANK = (JSON.parse(readFileSync('src/questions/bank.json', 'utf8')) as { questions: Question[] }).questions

export const main = (page: Page, name: string) => page.getByRole('button', { name, exact: true })

/** Finds the question on screen by its words and code. */
export async function onScreen(page: Page): Promise<Question> {
  const title = await page.locator('.round h1').textContent()
  const text = (await page.locator('.round-body').textContent())!
  const found = BANK.filter((q) => q.question === title && (q.kind === 'order' ? q.lines.every((l) => text.includes(l)) : text.includes((q.code ?? '').split('\n').join(q.kind === 'bug' ? '' : '\n'))) && text.includes(q.figure ?? '') && (!('options' in q) || q.options.every((o) => text.includes(o))))
  expect(found.length, title!).toBeGreaterThan(0)
  return found[0]!
}

/** Answers the question on screen. */
export async function answer(page: Page, right = true) {
  const q = await onScreen(page)
  if (q.kind === 'order') {
    const order = right ? q.answer : q.lines.map((_, i) => i)
    for (const i of order) await page.locator('.loose button').filter({ hasText: q.lines[i]!.trim() }).first().click()
  } else if (q.kind === 'bug') {
    const lines = q.code.split('\n').map((l, i) => ({ l, i })).filter((x) => x.l.trim())
    const at = lines.findIndex((x) => x.i === q.answer[0])
    await page.locator('.lines button').nth(right ? at : (at + 1) % lines.length).click()
  } else {
    const at = await page.locator('.options button').allTextContents()
    const i = at.indexOf(q.options[q.answer[0]!]!)
    await page.locator('.options button').nth(right ? i : (i + 1) % 4).click()
  }
  return q
}

/** Plays a round to its results, all right except the first `misses`. */
export async function playRound(page: Page, misses = 0, each?: (q: Question) => Promise<void>, button = 'Start round') {
  await main(page, button).click()
  for (let i = 0; i < 7; i++) {
    await expect(page.locator('.round .meta').first()).toContainText(`Question ${i + 1} of 7`)
    const q = await answer(page, i >= misses)
    await main(page, 'Check answer').click()
    await expect(page.locator('.answer h2')).toContainText(i < misses ? 'Not this time, 0 points' : 'Right, 2 points')
    await each?.(q)
    await main(page, i < 6 ? 'Next question' : 'See results').click()
  }
}
