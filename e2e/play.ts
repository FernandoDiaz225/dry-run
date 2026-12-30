import { readFileSync } from 'node:fs'
import { type Page, expect } from '@playwright/test'
import type { Question } from '../src/bank/schema'

const BANK = (JSON.parse(readFileSync('src/questions/bank.json', 'utf8')) as { questions: Question[] }).questions

export const main = (page: Page, name: string) => page.getByRole('button', { name, exact: true })

/** Finds the question on screen by its words, code and options. */
export async function onScreen(page: Page): Promise<Question> {
  const title = await page.locator('.round h1').textContent()
  const options = (await page.locator('.options button > span').allTextContents()).sort().join('|')
  const code = (await page.locator('.round .python').allTextContents()).join('').replace(/\n/g, '')
  const flat = (text = '') => text.replace(/\n/g, '')
  const found = BANK.filter((q) => q.question === title && (
    q.kind === 'order' ? q.lines.every((l) => code.includes(flat(l))) && code.startsWith(flat(q.head))
    : code === flat(q.figure) + flat(q.code) && (!('options' in q) || [...q.options].sort().join('|') === options)))
  expect(found.length, `${title} ${code}`).toBe(1)
  return found[0]!
}

/** Reads the lesson, if there is one before this question. */
export async function readLesson(page: Page) {
  await expect(page.locator('.round .actions button').first()).toBeVisible()
  const shown = await main(page, 'Try it').isVisible()
  if (shown) await main(page, 'Try it').click()
  return shown
}

/** Answers the question on screen. */
export async function answer(page: Page, right = true) {
  await readLesson(page)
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

/** The first miss leaves one more try. This misses that too. */
export async function missAgain(page: Page, q: Question) {
  await expect(page.getByText('You have one more try')).toBeVisible()
  if (q.kind === 'order') {
    // Move the first line to the end, or the one after it if that would be right.
    for (let n = 0; n < q.lines.length; n++) {
      const start = q.lines.map((_, i) => i)
      const next = [...start.slice(n + 1), ...start.slice(0, n + 1)]
      if (n === q.lines.length - 1 || q.valid.some((v) => v.join() === next.join())) continue
      for (let i = 0; i < q.lines.length; i++) await page.locator('.lines:not(.loose) button').first().click()
      for (const i of next) await page.locator('.loose button').filter({ hasText: q.lines[i]!.trim() }).first().click()
      break
    }
  } else {
    const all = page.locator(q.kind === 'bug' ? '.lines button' : '.options button')
    const good = q.kind === 'bug' ? q.code.split('\n').filter((l, i) => l.trim() && i < q.answer[0]!).length : (await all.allTextContents()).indexOf(q.options[q.answer[0]!]!)
    const open = await all.evaluateAll((b, skip) => b.findIndex((x, i) => i !== skip && !(x as HTMLButtonElement).disabled), good)
    await all.nth(open).click()
  }
  await main(page, 'Check answer').click()
}

/** Plays a round to its results, all right except the first `misses`. */
export async function playRound(page: Page, misses = 0, each?: (q: Question) => Promise<void>, button = 'Start round') {
  await main(page, button).click()
  for (let i = 0; i < 7; i++) {
    await readLesson(page)
    await expect(page.locator('.round .meta').first()).toContainText(`Question ${i + 1} of 7`)
    const q = await answer(page, i >= misses)
    await main(page, 'Check answer').click()
    if (i < misses) await missAgain(page, q)
    await expect(page.locator('.answer h2')).toContainText(i < misses ? 'Not this time, 0 points' : 'Right, 2 points')
    await each?.(q)
    await main(page, i < 6 ? 'Next question' : 'See results').click()
  }
}
