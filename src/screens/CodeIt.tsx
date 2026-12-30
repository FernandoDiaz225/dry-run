import { useState } from 'react'
import { LEVELS, conceptName } from '../bank'
import { ROUND_QUESTIONS, toPractice } from '../round'
import { useApp } from '../store'
import { T } from '../strings'

/** What to practice by writing code: the concepts missed here, and a message that asks Claude for a round on them. */
export function CodeIt() {
  const { s, toast } = useApp()
  const [failed, setFailed] = useState(false)
  // A concept that was renamed or removed in a newer version has no name any more.
  const list = toPractice(s.concepts).filter(conceptName).slice(0, ROUND_QUESTIONS).map((key) => ({ key, name: conceptName(key)!, unit: LEVELS[Number(key.split('/')[0]) - 1]!.unit }))
  const message = T.askMessage(list.map((c) => `- ${c.unit}: ${c.name}`).join('\n'))
  if (!list.length) return <><p>{T.codeItWhat}</p><p className="empty">{T.codeItNone}</p></>
  return (
    <>
      <p>{T.codeItWhat}</p>
      <ul className="rows">{list.map((c) => <li key={c.key} className="row"><span className="grow">{c.name}<small>{c.unit}</small></span></li>)}</ul>
      <h2>{T.askTitle}</h2>
      <p>{T.askText}</p>
      <p className="message">{message}</p>
      <button className="main" onClick={() => navigator.clipboard.writeText(message).then(() => { setFailed(false); toast({ text: T.copied }) }, () => setFailed(true))}>{T.askCopy}</button>
      {failed && <p role="alert" className="error gap">{T.copyByHand}</p>}
    </>
  )
}
