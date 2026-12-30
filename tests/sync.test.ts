import { afterEach, describe, expect, it, vi } from 'vitest'
import { type Progress, type RoundLog, merge, replay, same } from '../src/progress'
import { conceptStatus } from '../src/round'
import { INITIAL, reduce } from '../src/store'
import { makeCode, readCode, showCode, syncOnce } from '../src/sync'

const round = (id: string, at: number, s: 0 | 1 | 2 = 2, level = 1): RoundLog => ({
  id, at, level, ms: 1000 * at, items: ['a', 'b', 'c', 'd', 'e', 'f', 'g'].map((c) => ({ q: `u${level}-${c}-1a`, c: `${level}/${c}`, s })),
})
const progress = (change: Partial<Progress>): Progress => ({ log: [], erasedAt: 0, ...change })

const phoneA = progress({ log: [round('1', 1), round('2', 5, 0)] })
const phoneB = progress({ log: [round('1', 1), round('3', 3)] })
const phoneC = progress({ log: [round('4', 9)], erasedAt: 2 })

describe('combining phones', () => {
  it('keeps every round once, in time order', () => {
    const m = merge(phoneA, phoneB)
    expect(m.log.map((x) => x.id)).toEqual(['1', '3', '2'])
  })
  it('gives the same result in any order, any number of times', () => {
    for (const [a, b] of [[phoneA, phoneB], [phoneB, phoneC], [phoneA, phoneC]] as const) {
      expect(merge(a, b)).toEqual(merge(b, a))
      expect(merge(merge(a, b), b)).toEqual(merge(a, b))
    }
    expect(merge(merge(phoneA, phoneB), phoneC)).toEqual(merge(phoneA, merge(phoneB, phoneC)))
  })
  it('does not bring back erased rounds', () => expect(merge(phoneA, phoneC).log.map((x) => x.id)).toEqual(['2', '4']))
  it('works out mastery from both phones together', () => {
    const { concepts, goodRounds, best } = replay(merge(progress({ log: [round('1', 1)] }), progress({ log: [round('2', 2)] })).log)
    expect(conceptStatus(concepts['1/a'])).toBe('mastered')
    expect(goodRounds[1]).toBe(2)
    expect(best[1]).toEqual({ score: 14, ms: 1000 })
  })
  it('changes nothing in the app when there is nothing new', () => {
    const s = reduce(INITIAL, { do: 'merge', progress: phoneA })
    expect(s.log).toHaveLength(2)
    expect(reduce(s, { do: 'merge', progress: phoneA })).toBe(s)
  })
})

describe('the sync code', () => {
  it('is 20 characters and reads back however it is typed', () => {
    const code = makeCode()
    expect(code).toMatch(/^[0-9A-HJKMNP-TV-Z]{20}$/)
    expect(readCode(showCode(code))).toBe(code)
    expect(readCode(` ${showCode(code).toLowerCase().replaceAll('-', ' ')} `)).toBe(code)
    expect(readCode('oooo-iiii-llll-0000-1111')).toBe('00001111111100001111')
    expect(readCode('ABCD')).toBeNull()
  })
})

describe('syncing with the server', () => {
  afterEach(() => vi.unstubAllGlobals())
  /** A stand-in for the API that follows the same version rule. */
  function server(row: { version: number; data: Progress } | null, beforePut?: () => void) {
    const state = { row, puts: 0 }
    vi.stubGlobal('fetch', async (_: string, init: RequestInit) => {
      if (init.method === 'GET') return state.row ? Response.json(state.row) : new Response(null, { status: 404 })
      beforePut?.(); beforePut = undefined
      const body = JSON.parse(init.body as string) as { version: number; data: Progress }
      if (body.version !== (state.row?.version ?? 0)) return new Response(null, { status: 409 })
      state.row = { version: body.version + 1, data: body.data }
      state.puts++
      return Response.json({ version: state.row.version })
    })
    return state
  }
  it('uploads the first time and skips the upload when nothing changed', async () => {
    const api = server(null)
    await syncOnce('X', () => phoneA)
    expect(same(api.row!.data, phoneA)).toBe(true)
    await syncOnce('X', () => phoneA)
    expect(api.puts).toBe(1)
  })
  it('loses nothing when two phones save at the same moment', async () => {
    const api = server({ version: 1, data: phoneA }, () => { api.row = { version: 2, data: merge(phoneA, phoneC) } })
    const merged = await syncOnce('X', () => phoneB)
    expect(merged).toEqual(merge(merge(phoneA, phoneB), phoneC))
    expect(api.row).toMatchObject({ version: 3 })
  })
  it('says so when a code has nothing saved, or there is no internet', async () => {
    server(null)
    await expect(syncOnce('X', () => phoneA, true)).rejects.toMatchObject({ why: 'unknownCode' })
    vi.stubGlobal('fetch', async () => { throw new TypeError('Failed to fetch') })
    await expect(syncOnce('X', () => phoneA)).rejects.toMatchObject({ why: 'offline' })
  })
})
