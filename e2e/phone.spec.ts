import { readFileSync } from 'node:fs'
import { type Page, expect, test } from '@playwright/test'
import { answer, main, playRound } from './play'

const { questions, levels } = JSON.parse(readFileSync('src/questions/bank.json', 'utf8')) as { questions: { id: string; level: number; kind: string }[]; levels: { title: string; unit: string }[] }

async function fits(page: Page) {
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true)
}
const smallTaps = (page: Page) => page.locator('button:visible').evaluateAll((all) =>
  all.filter((b) => !b.closest('[inert]')).filter((b) => { const r = b.getBoundingClientRect(); return r.height < 44 || r.width < 44 }).map((b) => b.outerHTML.slice(0, 120)))

/** Saving takes a moment. Waits until the picked answer is in the phone's database, so a reload cannot beat it. */
const answerSaved = (page: Page) => expect.poll(() => page.evaluate(() => new Promise<boolean>((done) => {
  const open = indexedDB.open('dry-run')
  open.onsuccess = () => {
    const get = open.result.transaction('saves').objectStore('saves').get('current')
    get.onsuccess = () => { open.result.close(); done(!!get.result?.state.round?.picked.length) }
  }
}))).toBe(true)

test.beforeEach(async ({ page }) => { await page.goto('/'); await expect(main(page, 'Start round')).toBeVisible() })

test('plays a round, lists the misses and copies a message for a coding round', async ({ page, context, browserName }) => {
  await playRound(page, 2, async () => fits(page))
  await expect(page.locator('.hero strong')).toHaveText('10')
  await expect(page.getByRole('heading', { name: 'Work on these' })).toBeVisible()
  await expect(page.locator('.round .rows .row')).toHaveCount(2)
  await page.screenshot({ path: 'test-results/result.png' })
  await main(page, 'Progress').click()
  await expect(page.locator('.status.needsWork')).toHaveCount(2)
  await expect(page.locator('.status.oneClean')).toHaveCount(5)
  await page.screenshot({ path: 'test-results/progress.png' })
  await main(page, 'Code it').click()
  await expect(page.locator('.pane[data-on=true] .rows .row')).toHaveCount(2)
  await page.screenshot({ path: 'test-results/code.png' })
  if (browserName === 'chromium') {
    await context.grantPermissions(['clipboard-read', 'clipboard-write'])
    await main(page, 'Copy message').click()
    await expect(page.getByText('Copied')).toBeVisible()
    expect((await page.evaluate(() => navigator.clipboard.readText())).match(/^- Unit 1: /gm)).toHaveLength(2)
  }
})

test('every kind of question can be answered in every unit', async ({ page }) => {
  test.setTimeout(240_000)
  await main(page, 'Settings').click()
  await page.getByRole('switch', { name: /Open every unit/ }).click()
  await main(page, 'Close').click()
  const seen = new Set<string>()
  for (const [i, l] of levels.entries()) {
    await page.locator('.pane[data-on=true] .rows .row').nth(i).click()
    await page.locator('dialog').getByRole('button', { name: 'Start round' }).click()
    for (let n = 0; n < 7; n++) {
      await expect(page.locator('.round .meta').first()).toContainText(`Question ${n + 1} of 7`)
      const q = await answer(page)
      if (!seen.has(q.kind)) await page.screenshot({ path: `test-results/${q.kind}.png` })
      expect(await smallTaps(page), q.id).toEqual([])
      // Code must fit a phone without scrolling sideways.
      expect(await page.locator('.python').evaluateAll((all) => all.filter((x) => x.scrollWidth > x.clientWidth + 1).length), q.id).toBe(0)
      await main(page, 'Check answer').click()
      await expect(page.locator('.answer h2')).toContainText('Right, 2 points')
      await page.waitForTimeout(500)
      if (!seen.has(q.kind)) await page.screenshot({ path: `test-results/${q.kind}-answer.png` })
      seen.add(q.kind)
      await fits(page)
      await main(page, n < 6 ? 'Next question' : 'See results').click()
    }
    await expect(page.locator('.hero strong'), l.title).toHaveText('14')
    await main(page, 'Back to units').last().click()
  }
  expect([...seen].sort()).toEqual([...new Set(questions.map((q) => q.kind))].sort())
})

test('a hint costs a point', async ({ page }) => {
  await main(page, 'Start round').click()
  await page.getByRole('button', { name: /Show hint/ }).click()
  await answer(page)
  await main(page, 'Check answer').click()
  await expect(page.locator('.answer h2')).toContainText('Right, 1 point')
})

test('comes back paused where it left off after the app closes', async ({ page }) => {
  await main(page, 'Start round').click()
  const question = await page.locator('.round h1').textContent()
  await answer(page)
  await answerSaved(page)
  await page.reload()
  await expect(page.getByText('Paused', { exact: true })).toBeVisible()
  await main(page, 'Resume').click()
  await expect(page.locator('.round h1')).toHaveText(question!)
  await expect(main(page, 'Check answer')).toBeEnabled()
  await main(page, 'Code it').click()
  await expect(page.locator('.mini')).toBeVisible()
  // The content must end where the bottom bar starts, also when the mini bar makes it taller.
  await expect.poll(() => page.evaluate(() => Math.abs(document.querySelector('.pane[data-on=true]')!.getBoundingClientRect().bottom - document.querySelector('.bar')!.getBoundingClientRect().top))).toBeLessThan(1)
})

test('search ignores accents and survives switching tabs', async ({ page }) => {
  await main(page, 'Progress').click()
  await page.getByRole('searchbox').fill('DÍJK')
  await expect(page.locator('.pane[data-on=true] .rows .row')).toHaveText([/Dijkstra/])
  await main(page, 'Play').click()
  await main(page, 'Progress').click()
  await expect(page.getByRole('searchbox')).toHaveValue('DÍJK')
})

test('works at the largest text size, and tap areas are at least 44px', async ({ page }) => {
  await page.screenshot({ path: 'test-results/home.png' })
  await main(page, 'Settings').click()
  await page.screenshot({ path: 'test-results/settings.png' })
  await main(page, 'Largest').click()
  await main(page, 'Dark').click()
  await main(page, 'Close').click()
  for (const tab of ['Play', 'Progress', 'Code it']) {
    await main(page, tab).click()
    await fits(page)
    expect(await smallTaps(page)).toEqual([])
  }
  await main(page, 'Play').click()
  await main(page, 'Start round').click()
  await fits(page)
  await page.screenshot({ path: 'test-results/largest.png' })
})

test('erasing progress can be undone', async ({ page }) => {
  await main(page, 'Start round').click()
  await main(page, 'Back to units').click()
  await main(page, 'Settings').click()
  await main(page, 'Erase progress').click()
  await expect(main(page, 'Start round')).toBeVisible()
  await main(page, 'Undo').click()
  await expect(main(page, 'Resume')).toBeVisible()
})

test('saves a backup and loads it after erasing', async ({ page }, info) => {
  await main(page, 'Start round').click()
  await main(page, 'Back to units').click()
  await main(page, 'Settings').click()
  const saved = page.waitForEvent('download')
  await page.getByRole('button', { name: /^Save a backup/ }).click()
  const path = info.outputPath('backup.json')
  await (await saved).saveAs(path)
  await main(page, 'Settings').click()
  await main(page, 'Erase progress').click()
  await expect(main(page, 'Start round')).toBeVisible()
  await main(page, 'Settings').click()
  await page.locator('input[type=file]').setInputFiles(path)
  await expect(main(page, 'Resume')).toBeVisible()
})

test('works with no internet after the first load', async ({ page, context, browserName }) => {
  test.skip(browserName === 'webkit', 'Playwright cannot take WebKit service workers offline')
  await page.evaluate(() => navigator.serviceWorker.ready)
  await expect.poll(() => page.evaluate(async () => (await caches.keys()).length)).toBeGreaterThan(0)
  await page.reload()
  await context.setOffline(true)
  await page.reload()
  await main(page, 'Start round').click()
  await expect(page.locator('.round .meta').first()).toContainText('Question 1 of 7')
})
