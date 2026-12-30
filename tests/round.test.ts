import { describe, expect, it } from 'vitest'
import { BANK, LEVELS as UNITS, lessonOf } from '../src/bank'
import type { Question } from '../src/bank/schema'
import { type Attempt, type History, beats, clock, conceptStatus, fold, keyOf, REVIEW, dueAt, newRound, pickConcepts, pickQuestion, reviewOrder, scoreAnswer, toPractice } from '../src/round'
import { INITIAL, type State, focusDone, gotOnce, isOpen, lessonNow, reduce, repair } from '../src/store'

const LEVELS = UNITS.map((l) => l.number)
const attempts = (...list: [number, number][]) => list.map(([s, r]) => ({ s, r }) as Attempt)
const history = (concepts: History['concepts'], rounds: History['rounds']): History => ({ concepts, rounds, asked: {} })
const keys = (level: number) => [...new Set(BANK.filter((q) => q.level === level).map(keyOf))]

it('scores 2, 1 and 0', () => expect([scoreAnswer(true, false), scoreAnswer(true, true), scoreAnswer(false, false), scoreAnswer(false, true)]).toEqual([2, 1, 0, 0]))
it('ranks by score, then by faster time', () => {
  expect(beats({ score: 10, ms: 9 }, { score: 9, ms: 1 })).toBe(true)
  expect(beats({ score: 10, ms: 9 }, { score: 10, ms: 10 })).toBe(true)
  expect(beats({ score: 10, ms: 10 }, { score: 10, ms: 10 })).toBe(false)
})
it('masters after a 2 in two different rounds and loses it after a miss', () => {
  expect(conceptStatus([])).toBe('untested')
  expect(conceptStatus(attempts([2, 1]))).toBe('oneClean')
  expect(conceptStatus(attempts([2, 1], [2, 1]))).toBe('oneClean')
  expect(conceptStatus(attempts([2, 1], [2, 2]))).toBe('mastered')
  expect(conceptStatus(attempts([2, 1], [2, 2], [1, 3]))).toBe('needsWork')
  expect(conceptStatus(attempts([2, 1], [2, 2], [0, 3], [2, 4]))).toBe('oneClean')
  // Two questions on it in one round: both have to be right, in either order.
  expect(conceptStatus(attempts([0, 1], [2, 1]))).toBe('needsWork')
  expect(conceptStatus(attempts([2, 1], [0, 1]))).toBe('needsWork')
})
it('formats time and folds accents', () => {
  expect([clock(65_400), clock(3_725_000), clock(-5)]).toEqual(['1:05', '1:02:05', '0:00'])
  expect(fold('Oración')).toBe('oracion')
})

describe('picking concepts', () => {
  const pick = (level: number, h: History, open = LEVELS) => pickConcepts(BANK, level, open, h)

  it('starts a unit with its first 7 concepts, or all of them when there are fewer', () => {
    for (const level of LEVELS) {
      const chosen = pick(level, history({}, {}))
      expect(chosen).toHaveLength(7)
      expect(new Set(chosen)).toEqual(new Set(keys(level).slice(0, 7)))
      expect(chosen.every((k) => k.startsWith(`${level}/`))).toBe(true)
    }
  })
  it('later rounds take the 2 oldest misses and 5 core, untested first', () => {
    const [a, b, c, d, e, f, g, ...untested] = keys(1)
    const h = history({ [a!]: attempts([0, 3]), [b!]: attempts([1, 1]), [c!]: attempts([0, 2]), [d!]: attempts([2, 1]), [e!]: attempts([2, 2]), [f!]: attempts([2, 1], [2, 2]), [g!]: attempts([2, 1], [2, 2]) }, { 1: 3 })
    const chosen = pick(1, h)
    expect(chosen).toEqual(expect.arrayContaining([b, c]))
    expect(chosen.filter((k) => untested.includes(k))).toHaveLength(5)
  })
  it('uses core when there are no misses', () => {
    const [a, b, ...rest] = keys(1)
    const chosen = pick(1, history({ [a!]: attempts([2, 1], [2, 2]), [b!]: attempts([2, 1], [2, 2]) }, { 1: 2 }))
    expect(chosen.every((k) => rest.includes(k))).toBe(true)
  })
  it('mixes in misses from earlier units and 1 mastered review, but nothing from later units', () => {
    const [m1, m2, miss] = keys(1)
    const h = history({ [m1!]: attempts([2, 1], [2, 4]), [m2!]: attempts([2, 1], [2, 2]), [miss!]: attempts([0, 5]), [keys(1101)[0]!]: attempts([1, 6]), [keys(5)[0]!]: attempts([0, 1]) }, { 1: 2, 2: 1 })
    const chosen = pick(2, h, [1, 1101, 2, 3, 5])
    expect(chosen).toHaveLength(7)
    expect(chosen.filter((k) => k.startsWith('2/'))).toHaveLength(4)
    expect(chosen).toEqual(expect.arrayContaining([miss, keys(1101)[0], m2]))
    // Unit 5 comes later, so its miss waits.
    expect(chosen).not.toContain(keys(5)[0])
  })
})

describe('picking questions', () => {
  const build = BANK.filter((q) => keyOf(q) === '1/build')
  it('goes through every template before showing the same code with other numbers', () => {
    const families = new Set(build.map((q) => q.family))
    expect([build.length, families.size]).toEqual([8, 3])
    const asked: string[] = []
    for (let i = 0; i < 24; i++) asked.push(pickQuestion(build, asked).id)
    const family = (id: string) => build.find((q) => q.id === id)!.family
    for (let i = 0; i < 24; i += 3) expect(new Set(asked.slice(i, i + 3).map(family)).size).toBe(3)
    for (let i = 1; i < 24; i++) expect(family(asked[i]!)).not.toBe(family(asked[i - 1]!))
    // Within a template, every version is used before one repeats.
    for (const f of families) {
      const versions = build.filter((q) => q.family === f).length
      const mine = asked.filter((id) => family(id) === f)
      expect(new Set(mine.slice(0, versions)).size).toBe(versions)
    }
  })
  it('ignores questions that are gone', () => expect(build).toContain(pickQuestion(build, ['u1-gone-1a'])))
  it('asks in the order things are taught, and starts each concept with an easy question', () => {
    for (const level of LEVELS) {
      const round = newRound(BANK, level, LEVELS, INITIAL).ids.map((id) => BANK.find((q) => q.id === id)!)
      const spots = round.map((q) => keys(level).indexOf(keyOf(q)))
      expect(spots).toEqual(spots.toSorted((a, b) => a - b))
      expect(new Set(round.map((q) => q.id)).size).toBe(7)
    }
    const first = BANK.filter((q) => keyOf(q) === '1/functions')
    for (let i = 0; i < 20; i++) expect(pickQuestion(first).difficulty).toBe(1)
  })
  it('shuffles all four options', () => {
    const round = newRound(BANK, 1, [1], INITIAL)
    for (const order of round.optionOrder) expect([...order].sort()).toEqual([0, 1, 2, 3])
  })
})

/** Two different wrong answers. */
function wrong(q: Question): number[][] {
  if (q.kind !== 'order') return [[q.answer[0]! + 1], [q.answer[0]! + 2]]
  const shown = q.lines.map((_, n) => n)
  const turned = shown.map((n) => shown.map((_, i) => (i + n) % shown.length))
  return [...turned, shown.toReversed()].filter((x) => !q.valid.some((v) => v.join() === x.join()))
}
/** Answers the question on screen and checks it. */
function answer(s: State, q: Question, picked: readonly number[]): State {
  if (q.kind === 'order') {
    for (const line of [...s.round!.picked]) s = reduce(s, { do: 'place', line })
    for (const line of picked) s = reduce(s, { do: 'place', line })
  } else s = reduce(s, { do: 'pick', at: picked[0]! })
  return reduce(s, { do: 'check', question: q })
}
/** Plays a whole round. Misses the first `misses` questions. */
function play(s: State, misses: number, level = 1): State {
  let out = reduce(s, { do: 'start', round: newRound(BANK, level, LEVELS.filter((n) => isOpen(s, n)), s) })
  const questions: Question[] = out.round!.ids.map((id) => BANK.find((q) => q.id === id)!)
  questions.forEach((q, i) => {
    if (i < misses) out = answer(answer(out, q, wrong(q)[0]!), q, wrong(q)[1]!)
    else out = answer(out, q, q.answer)
    out = reduce(out, { do: 'next', questions, id: crypto.randomUUID(), at: Date.now() })
  })
  return out
}

describe('a round', () => {
  it('ends with a result and a high score', () => {
    const s = play(INITIAL, 1)
    expect(s.view).toBe('result')
    expect(s.best[1]!.score).toBe(12)
    expect(play(s, 3).best[1]!.score).toBe(12)
  })
  it('opens the next unit after two good rounds with every concept right once', () => {
    const twice = play(play(INITIAL, 0), 0)
    expect(isOpen(play(INITIAL, 0), 1101)).toBe(false)
    expect(isOpen(twice, 1101)).toBe(true)
    // It stays open after a bad round.
    expect(isOpen(play(twice, 7), 1101)).toBe(true)
  })
  it('stays locked while a concept was never right, however good the scores', () => {
    const s = play(play(INITIAL, 1), 1)
    expect(s.goodRounds[1]).toBe(2)
    expect(gotOnce(s, 1)).toBeLessThan(14)
    expect(isOpen(s, 1101)).toBe(false)
    expect(isOpen(play(play(s, 0), 0), 1101)).toBe(true)
  })
  it('masters a whole level with enough clean rounds, then keeps working', () => {
    let s = INITIAL
    for (let i = 0; i < 4; i++) s = play(s, 0)
    expect(keys(1).every((k) => conceptStatus(s.concepts[k]) === 'mastered')).toBe(true)
    expect(play(s, 0).view).toBe('result')
    expect(play(s, 0, 2).best[2]!.score).toBe(14)
  })
  it('only counts time while running', () => {
    let s = reduce(INITIAL, { do: 'start', round: newRound(BANK, 1, [1], INITIAL) })
    // Reading a lesson does not cost time.
    s = reduce(s, { do: 'tick', ms: 1000, at: 1 })
    expect(s.round!.elapsedMs).toBe(0)
    s = reduce(reduce(s, { do: 'read', key: lessonNow(s)! }), { do: 'tick', ms: 1000, at: 1 })
    s = reduce(reduce(s, { do: 'pause' }), { do: 'tick', ms: 1000, at: 1 })
    expect(s.round!.elapsedMs).toBe(1000)
    const q = BANK.find((x) => x.kind === 'choice')!
    s = answer(reduce(s, { do: 'resume' }), q, q.answer)
    expect(reduce(s, { do: 'tick', ms: 1000, at: 1 }).round!.elapsedMs).toBe(1000)
  })
})

describe('trial and error', () => {
  const q = BANK.find((x) => x.kind === 'output')!
  const start = reduce(INITIAL, { do: 'start', round: { ...newRound(BANK, 1, [1], INITIAL), ids: [q.id, q.id] } })
  const [bad, worse] = [q.answer[0]! + 1, q.answer[0]! + 2]
  it('shows the hint after a first miss and gives 1 point for the second try', () => {
    let s = answer(start, q, [bad])
    expect(s.round).toMatchObject({ checked: false, tried: [bad], picked: [], hint: true, scores: [] })
    // The same wrong option cannot be picked again.
    expect(reduce(s, { do: 'pick', at: bad }).round!.picked).toEqual([])
    s = answer(s, q, q.answer)
    expect(s.round).toMatchObject({ checked: true, scores: [1] })
    expect(reduce(s, { do: 'next', questions: [q], id: 'x', at: 1 }).round).toMatchObject({ tried: undefined, hint: false })
  })
  it('gives 0 after two misses', () => expect(answer(answer(start, q, [bad]), q, [worse]).round).toMatchObject({ checked: true, scores: [0] }))
  it('keeps a wrong order on screen, and wants a change before the next check', () => {
    const o = BANK.find((x) => x.kind === 'order')!
    const s = answer({ ...start, round: { ...start.round!, ids: [o.id] } }, o, wrong(o)[0]!)
    expect(s.round!.picked).toEqual(wrong(o)[0])
    expect(reduce(s, { do: 'check', question: o })).toBe(s)
    expect(answer(s, o, o.answer).round!.scores).toEqual([1])
  })
})

describe('lessons', () => {
  const start = (s: State, level = 1001) => reduce(s, { do: 'start', round: newRound(BANK, level, [1001], s) })
  it('come before the first question on a concept, once', () => {
    let s = start(INITIAL)
    const key = lessonNow(s)!
    expect(lessonOf(key)!.text).toBeTruthy()
    s = reduce(s, { do: 'read', key })
    expect(lessonNow(s)).toBeNull()
  })
  it('do not come back for something already played, and interview sets have none', () => {
    const played = play(INITIAL, 0, 1001)
    expect(start(played).round!.ids.every((_, index) => !lessonNow({ ...start(played), round: { ...start(played).round!, index } }))).toBe(true)
    expect(lessonNow(start(INITIAL, 13))).toBeNull()
  })
})

describe('new units before old ones', () => {
  it('keep a unit open that was already played', () => {
    expect(isOpen(INITIAL, 1)).toBe(false)
    const s = play(INITIAL, 5, 1)
    expect([isOpen(s, 1001), isOpen(s, 1002), isOpen(s, 1), isOpen(s, 1101)]).toEqual([true, false, true, false])
  })
  it('can be played from the very first unit up to Unit 1', () => {
    let s: State = INITIAL
    for (const l of UNITS.filter((x) => x.unit.startsWith('Unit 0.'))) {
      expect(isOpen(s, l.number), l.unit).toBe(true)
      for (let i = 0; i < 3 && (i < 2 || gotOnce(s, l.number) < Object.keys(l.concepts).length); i++) s = play(s, 0, l.number)
    }
    expect(isOpen(s, 1)).toBe(true)
  })
})

describe('putting lines in order', () => {
  const q = BANK.find((x) => x.kind === 'order' && x.valid.length > 1)!
  const start = reduce(INITIAL, { do: 'start', round: { ...newRound(BANK, 1, [1], INITIAL), ids: [q.id] } })
  it('adds a line, takes it out again, and only checks a full list', () => {
    let s = reduce(reduce(start, { do: 'place', line: 2 }), { do: 'place', line: 0 })
    expect(s.round!.picked).toEqual([2, 0])
    s = reduce(s, { do: 'place', line: 2 })
    expect(s.round!.picked).toEqual([0])
    expect(reduce(s, { do: 'check', question: q }).round!.checked).toBe(false)
  })
  it('accepts every order that works', () => {
    if (q.kind !== 'order') throw new Error()
    expect(q.valid.length).toBeGreaterThan(1)
    for (const order of q.valid) {
      const s = order.reduce((acc, line) => reduce(acc, { do: 'place', line }), start)
      expect(reduce(s, { do: 'check', question: q }).round!.scores).toEqual([2])
    }
  })
})

it('lists misses, oldest first', () =>
  expect(toPractice({ a: attempts([0, 4]), b: attempts([2, 1]), c: attempts([2, 1], [1, 2]), d: attempts([0, 1], [2, 5]) })).toEqual(['c', 'a']))

describe('loading saved progress', () => {
  const known = new Set(BANK.map((q) => q.id))
  it('survives nonsense', () => { for (const x of [null, 5, 'x', {}]) expect(repair(x, known).view).toBe('home') })
  it('drops a round whose question no longer exists', () => {
    const s = reduce(INITIAL, { do: 'start', round: { ...newRound(BANK, 1, [1], INITIAL), ids: ['u1-gone-1a'] } })
    expect(repair(s, known)).toMatchObject({ round: null, view: 'home' })
  })
})

describe('review', () => {
  const DAY = 86_400_000
  const on = (...list: [number, number][]) => list.map(([s, day], r) => ({ s, r, at: day * DAY }) as Attempt)
  it('waits longer after every clean answer and starts over after a miss', () => {
    expect(dueAt(on([2, 0])) / DAY).toBe(1)
    expect(dueAt(on([2, 0], [2, 1])) / DAY).toBe(4)
    expect(dueAt(on([2, 0], [2, 1], [2, 4])) / DAY).toBe(11)
    expect(dueAt(on([2, 0], [2, 1], [0, 4])) / DAY).toBe(4)
    expect(dueAt(on(...Array.from({ length: 9 }, (_, i): [number, number] => [2, i]))) / DAY).toBe(68)
  })
  it('puts misses first, then what is due, then the rest', () => {
    const concepts = { late: on([2, 9]), due: on([2, 1]), missed: on([0, 9]), older: on([2, 0]) }
    expect(reviewOrder(concepts, 9.5 * DAY)).toEqual({ missed: ['missed'], due: ['older', 'due'], later: ['late'] })
  })
  it('is 7 different questions even after one small unit', () =>
    expect(new Set(newRound(BANK, REVIEW, [], play(INITIAL, 1, 1001)).ids).size).toBe(7))
  it('builds a round of 7 from what was played, misses included', () => {
    const s = play(play(INITIAL, 2), 0, UNITS.find((l) => l.track === 'interview')!.number)
    const round = newRound(BANK, REVIEW, [], s)
    const chosen = round.ids.map((id) => keyOf(BANK.find((q) => q.id === id)!))
    expect(new Set(chosen).size).toBe(7)
    expect(chosen).toEqual(expect.arrayContaining(toPractice(s.concepts)))
    expect(chosen.every((k) => s.concepts[k])).toBe(true)
  })
})

it('gives most rounds a "put the lines in order"', () => {
  const kinds = (level: number) => newRound(BANK, level, LEVELS, INITIAL).ids.map((id) => BANK.find((q) => q.id === id)!.kind)
  for (const unit of ['Unit 7', 'Unit 8', 'Unit 9']) {
    const level = UNITS.find((l) => l.unit === unit)!.number
    const rounds = Array.from({ length: 40 }, () => kinds(level).includes('order'))
    expect(rounds.filter(Boolean).length, unit).toBeGreaterThan(20)
  }
})

it('keeps interview sets open from the start', () =>
  expect(UNITS.filter((l) => isOpen(INITIAL, l.number)).map((l) => l.unit)).toEqual(['Unit 0.1', ...UNITS.filter((l) => l.track === 'interview').map((l) => l.unit)]))

describe('the Pomodoro', () => {
  const started = reduce(INITIAL, { do: 'start', round: newRound(BANK, 1, [1], INITIAL) })
  const running = reduce(started, { do: 'read', key: lessonNow(started)! })
  const run = (s: State, minutes: number, at: number) => reduce(s, { do: 'tick', ms: minutes * 60_000, at: at * 60_000 })
  it('adds up over rounds, and counts reading the answer', () => {
    let s = run(running, 12, 100)
    expect(focusDone(s)).toBe(false)
    s = { ...s, round: { ...s.round!, checked: true } }
    s = run(s, 8, 108)
    expect(s.round!.elapsedMs).toBe(12 * 60_000)
    expect(focusDone(s)).toBe(true)
  })
  it('starts over after a long time away, and after a break', () => {
    expect(run(run(running, 19, 100), 2, 200).focus.ms).toBe(2 * 60_000)
    const rest = reduce(run(running, 20, 100), { do: 'break', until: 5 })
    expect(rest.focus).toEqual({ ms: 0, at: 0, breakUntil: 5 })
    expect(reduce(rest, { do: 'start', round: running.round! }).focus.breakUntil).toBe(0)
  })
  it('can be turned off', () => expect(focusDone(run(reduce(running, { do: 'set', change: { pomodoro: 0 } }), 99, 100))).toBe(false))
})
