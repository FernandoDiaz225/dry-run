import { type ReactNode, useEffect, useRef, useState } from 'react'
import { BY_ID, conceptName, lessonOf, unitName } from '../bank'
import { type Question, sameOrder } from '../bank/schema'
import { Code, Line, columns } from '../code'
import { REVIEW, type Round, clock, isComplete, isRight, keyOf, total } from '../round'
import { BREAK_MS, type Result, focusDone, lessonNow, useApp } from '../store'
import { T } from '../strings'
import { Cells, Icon } from '../ui'
import { LessonSheet, LessonText } from './Lesson'

export function RoundScreen() {
  const { s, act } = useApp()
  const r = s.round!
  const q = BY_ID.get(r.ids[r.index]!)!
  const body = useRef<HTMLDivElement>(null)
  const heading = useRef<HTMLHeadingElement>(null)
  const result = useRef<HTMLDivElement>(null)
  const [help, setHelp] = useState(false)
  const again = useRef<HTMLParagraphElement>(null)
  const teach = lessonNow(s)
  // Checking the same wrong order twice would waste the second try.
  const ready = isComplete(q, r.picked) && !(r.tried && sameOrder(r.tried, r.picked))
  const last = r.index + 1 === r.ids.length

  useEffect(() => { body.current?.scrollTo(0, 0); heading.current?.focus({ preventScroll: true }) }, [r.index, teach])
  useEffect(() => { if (r.tried && !r.checked) again.current?.scrollIntoView({ block: 'center' }) }, [r.tried, r.checked])
  useEffect(() => {
    if (!r.checked) return
    const calm = matchMedia('(prefers-reduced-motion: reduce)').matches
    // Shows the verdict without pushing the code and the marked answers off the top.
    result.current?.querySelector('h2')?.scrollIntoView({ block: 'center', behavior: calm ? 'instant' : 'smooth' })
  }, [r.checked])

  return (
    <div className="round">
      <div className="top">
        <button className="round-button" aria-label={T.back} onClick={() => act({ do: 'home' })}><Icon name="back" /></button>
        <span className="time" role="timer">{clock(r.elapsedMs)}{s.settings.pomodoro > 0 && <small>{focusDone(s) ? T.focusOver : T.focusLeft(Math.ceil(s.settings.pomodoro - s.focus.ms / 60_000))}</small>}</span>
        <button className="round-button" aria-label={T.pause} disabled={r.paused} onClick={() => act({ do: 'pause' })}><Icon name="pause" /></button>
      </div>
      <Cells scores={r.scores} count={r.ids.length} now={r.index} />
      {r.paused ? (
        <>
          <div className="round-body center"><h2>{T.paused}</h2><p>{T.pausedText}</p></div>
          <div className="actions"><button className="main" onClick={() => act({ do: 'resume' })}>{T.resume}</button></div>
        </>
      ) : teach ? (
        <>
          <div className="round-body" ref={body}>
            <p className="meta">{T.newIdea}</p>
            <h1 ref={heading} tabIndex={-1}>{conceptName(teach)}</h1>
            <LessonText lesson={lessonOf(teach)!} />
          </div>
          <div className="actions"><button className="main" onClick={() => act({ do: 'read', key: teach })}>{T.tryIt}</button></div>
        </>
      ) : (
        <>
          <div className="round-body" ref={body}>
            <p className="meta">{T.questionOf(r.index + 1, r.ids.length)}</p>
            <h1 ref={heading} tabIndex={-1}>{q.question}</h1>
            {q.figure && <pre className="python figure">{q.figure}</pre>}
            {q.kind === 'bug' ? <BugLines q={q} r={r} /> : q.kind === 'order' ? <OrderLines q={q} r={r} /> : <Options q={q} r={r} />}
            {r.tried && !r.checked && <p className="again" role="alert" ref={again}><b>{T.notYet}</b> {T.oneMore}</p>}
            {r.hint && <p className="hint"><b>{T.hint}</b> {q.hint}</p>}
            {!r.hint && !r.checked && (
              <button className="row" onClick={() => act({ do: 'hint' })}><span className="grow">{T.showHint}<small>{T.hintCost}</small></span><Icon name="next" /></button>
            )}
            {lessonOf(keyOf(q)) && <button className="row" onClick={() => setHelp(true)}><span className="grow">{T.readLesson}<small>{T.lessonFree}</small></span><Icon name="next" /></button>}
            {help && <LessonSheet of={keyOf(q)} onClose={() => setHelp(false)} />}
            <div aria-live="polite" ref={result}>{r.checked && <Answer q={q} r={r} />}</div>
          </div>
          <div className="actions">
            {r.checked
              ? <button className="main" onClick={() => act({ do: 'next', questions: r.ids.map((id) => BY_ID.get(id)!), id: crypto.randomUUID(), at: Date.now() })}>{last ? T.finish : T.next}</button>
              : <button className="main" disabled={!ready} onClick={() => act({ do: 'check', question: q })}>{ready ? T.check : q.kind === 'bug' ? T.pickLine : q.kind === 'order' ? T.pickOrder : T.pickFirst}</button>}
          </div>
        </>
      )}
    </div>
  )
}

type Of<K extends Question['kind']> = { q: Extract<Question, { kind: K }>; r: Round }

const Mark = ({ mark }: { mark: string }) => (
  mark === 'good' ? <b>{T.correct}<Icon name="check" /></b> : mark === 'miss' ? <b>{T.yourPick}<Icon name="close" /></b> : null
)
const markOf = (r: Round, i: number, answer: number) => {
  const mine = r.picked.includes(i)
  return !r.checked ? (mine ? 'picked' : r.tried?.includes(i) ? 'miss' : '') : i === answer ? 'good' : mine ? 'miss' : ''
}

function Options({ q, r }: Of<'output' | 'choice'>) {
  const { act } = useApp()
  return (
    <>
      {q.code && <Code code={q.code} />}
      <div className="options">
        {r.optionOrder[r.index]!.map((i) => {
          const mark = markOf(r, i, q.answer[0]!)
          return (
            <button key={i} className={mark} aria-pressed={r.picked.includes(i)} disabled={r.checked || r.tried?.includes(i)} onClick={() => act({ do: 'pick', at: i })}>
              <span className={q.kind === 'output' ? 'grow mono' : 'grow'}>{q.options[i]}</span><Mark mark={mark} />
            </button>
          )
        })}
      </div>
    </>
  )
}

function BugLines({ q, r }: Of<'bug'>) {
  const { act } = useApp()
  const lines = q.code.split('\n')
  return (
    <div className="python lines" style={columns(lines)}>
      {lines.map((line, i) => {
        const mark = markOf(r, i, q.answer[0]!)
        return line.trim()
          ? <button key={i} className={mark} aria-pressed={r.picked.includes(i)} disabled={r.checked || r.tried?.includes(i)} onClick={() => act({ do: 'pick', at: i })}><span className="grow"><Line text={line} /></span><Mark mark={mark} /></button>
          : <br key={i} />
      })}
    </div>
  )
}

function OrderLines({ q, r }: Of<'order'>) {
  const { act } = useApp()
  const head = q.head.split('\n')
  const left = q.lines.map((_, i) => i).filter((i) => !r.picked.includes(i))
  const right = r.checked && isRight(q, r.picked)
  const button = (i: number) => (
    <button key={i} disabled={r.checked} onClick={() => act({ do: 'place', line: i })}><span className="grow"><Line text={q.lines[i]!} /></span></button>
  )
  return (
    <>
      <h2 className="label">{T.yourCode}</h2>
      <div className={`python lines ${right ? 'all-good' : ''}`} style={columns([...head, ...q.lines])}>
        {head.map((line) => <p key={line}><span><Line text={line} /></span></p>)}
        {r.picked.map(button)}
        {!r.checked && <p className="empty-line">{r.picked.length ? T.tapToRemove : T.tapToAdd}</p>}
      </div>
      {left.length > 0 && (
        <>
          <h2 className="label">{T.linesLeft}</h2>
          <div className="python lines loose" style={columns([...head, ...q.lines])}>{left.map(button)}</div>
        </>
      )}
    </>
  )
}

function Answer({ q, r }: { q: Question; r: Round }) {
  const right = isRight(q, r.picked)
  let extra: ReactNode = null
  if (q.kind === 'bug') extra = <><p className="code-note">{q.result}</p><h3>{T.fixedLine}</h3><Code code={q.fix} /></>
  if (q.kind === 'order' && !right) extra = <><h3>{T.oneRightOrder}</h3><Code code={[q.head, ...q.answer.map((i) => q.lines[i]!)].join('\n')} /></>
  if (q.kind === 'output' && q.trace) extra = (
    <>
      <h3>{T.trace}</h3>
      <div className="table" tabIndex={0} role="group" aria-label={T.trace}>
        <table>
          <thead><tr>{q.trace.names.map((n) => <th key={n} scope="col">{n}</th>)}</tr></thead>
          <tbody>{q.trace.rows.map((row, i) => <tr key={i}>{row.map((v, j) => <td key={j}>{v}</td>)}</tr>)}</tbody>
        </table>
      </div>
    </>
  )
  return (
    <div className="answer">
      <h2>{right ? T.right : T.wrong}, {T.points(r.scores[r.index] ?? 0)}</h2>
      <p>{q.explanation}</p>
      {extra}
      <p className="meta gap">{unitName(q.level)}: {conceptName(keyOf(q))}</p>
    </div>
  )
}

export function ResultScreen({ result }: { result: Result }) {
  const { s, act, start } = useApp()
  const rest = focusDone(s)
  const missed = result.ids.map((id) => BY_ID.get(id)!).filter((_, i) => result.scores[i]! < 2)
  return (
    <div className="round">
      <div className="top">
        <button className="round-button" aria-label={T.back} onClick={() => act({ do: 'home' })}><Icon name="back" /></button>
        <span className="time">{result.level === REVIEW ? T.reviewRound : T.roundDone(unitName(result.level)!)}</span>
        <span className="round-button" />
      </div>
      <div className="round-body">
        <section className="hero score">
          <p>{result.isBest ? T.newBest : T.bestToBeat(result.best.score, clock(result.best.ms))}</p>
          <h1><strong>{total(result.scores)}</strong> {T.outOf14}</h1>
          <Cells scores={result.scores} count={result.ids.length} />
          <p>{T.finishedIn(clock(result.ms))}</p>
        </section>
        {rest && <p className="gap">{T.focusDoneText(s.settings.pomodoro)}</p>}
        {missed.length ? (
          <>
            <h2>{T.missed}</h2>
            <p>{T.missedText}</p>
            <ul className="rows">{missed.map((q) => <li key={q.id} className="row"><span className="grow">{conceptName(keyOf(q))}<small>{unitName(q.level)}</small></span></li>)}</ul>
          </>
        ) : <p className="gap">{T.cleanRound}</p>}
      </div>
      <div className="actions">
        {rest && <button className="main" onClick={() => act({ do: 'break', until: Date.now() + BREAK_MS })}>{T.takeBreak}</button>}
        <button className={rest ? 'text' : 'main'} onClick={() => start(result.level)}>{T.playAgain}</button>
        {!rest && <button className="text" onClick={() => act({ do: 'home' })}>{T.toUnits}</button>}
      </div>
    </div>
  )
}
