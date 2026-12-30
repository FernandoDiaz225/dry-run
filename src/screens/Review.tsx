import { useState } from 'react'
import { BY_ID, conceptName, lessonOf, unitName } from '../bank'
import type { Question } from '../bank/schema'
import { Code } from '../code'
import { REVIEW, keyOf, reviewOrder } from '../round'
import { useApp } from '../store'
import { T } from '../strings'
import { Icon, Sheet } from '../ui'
import { LessonText } from './Lesson'

/** Misses to read again, and a round that mixes them with older concepts just before they fade. */
export function Review() {
  const { s, act, start } = useApp()
  const [shown, setShown] = useState<Question | null>(null)
  // A concept that was renamed or removed in a newer version has no name any more.
  const known = (keys: string[]) => keys.filter(conceptName)
  const order = reviewOrder(s.concepts, Date.now())
  const missed = known(order.missed)
  const due = known(order.due)
  if (!s.log.length) return <><p>{T.reviewWhat}</p><p className="empty">{T.reviewNone}</p></>
  return (
    <>
      <section className="hero">
        <h2>{T.reviewRound}</h2>
        <p>{T.reviewCount(missed.length, due.length)}</p>
        {s.round
          ? <button className="main" onClick={() => act({ do: 'resume' })}>{T.resumeFirst}</button>
          : <button className="main" onClick={() => start(REVIEW)}>{T.startReview}</button>}
      </section>
      <p className="gap">{T.reviewWhat}</p>
      {missed.length > 0 && (
        <>
          <h2>{T.missed}</h2>
          <ul className="rows">
            {missed.map((key) => {
              const q = BY_ID.get(s.asked[key]![s.concepts[key]!.findLastIndex((a) => a.s < 2)]!)
              return (
                <li key={key}>
                  <button className="row" disabled={!q} onClick={() => setShown(q!)}>
                    <span className="grow">{conceptName(key)}<small>{unitName(Number(key.split('/')[0]))}</small></span><Icon name="next" />
                  </button>
                </li>
              )
            })}
          </ul>
        </>
      )}
      {shown && <Sheet title={conceptName(keyOf(shown))!} onClose={() => setShown(null)}><Solved q={shown} /></Sheet>}
    </>
  )
}

/** A question with its answer and the reason, for reading. */
function Solved({ q }: { q: Question }) {
  const lines = q.kind === 'order' ? [q.head, ...q.answer.map((i) => q.lines[i]!)].join('\n') : q.code
  return (
    <div className="solved">
      <h3>{q.question}</h3>
      {q.figure && <pre className="python figure">{q.figure}</pre>}
      {lines && <Code code={lines} />}
      {'options' in q && <p><b>{T.answerIs}</b> {q.options[q.answer[0]!]}</p>}
      {q.kind === 'bug' && <><p><b>{T.wrongLine}</b></p><Code code={q.code.split('\n')[q.answer[0]!]!.trim()} /><p><b>{T.fixedLine}</b></p><Code code={q.fix} /></>}
      <p>{q.explanation}</p>
      {lessonOf(keyOf(q)) && <><h2>{T.theIdea}</h2><LessonText lesson={lessonOf(keyOf(q))!} /></>}
    </div>
  )
}
