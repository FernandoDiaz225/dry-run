import { useEffect, useState } from 'react'
import { LEVELS, unitName } from '../bank'
import type { Level } from '../bank/schema'
import { clock } from '../round'
import { focusDone, gotOnce, isOpen, passed, useApp } from '../store'
import { T } from '../strings'
import { Cells, Icon, Segments, Sheet } from '../ui'

export function Home() {
  const { s, act, toast, start } = useApp()
  const [shown, setShown] = useState<Level | null>(null)
  const r = s.round
  const units = LEVELS.filter((l) => l.track === s.track)
  const played = (l: Level) => s.rounds[l.number] ?? 0
  const upNext = s.track === 'course'
    // The furthest open unit. With every unit open, the first one not passed yet.
    ? units.find((l) => isOpen(s, l.number) && !passed(s, l.number)) ?? units.at(-1)!
    // Interview sets take turns, so the topics stay mixed.
    : units.reduce((a, b) => (played(b) < played(a) ? b : a))
  return (
    <>
      <section className="hero">
        {s.focus.breakUntil > 0 && !r ? <Break /> : r ? (
          <>
            <p>{T.leftOff}</p>
            <h2>{unitName(r.level) ?? T.reviewRound}, {T.questionOf(r.index + 1, r.ids.length).toLowerCase()}</h2>
            <Cells scores={r.scores} count={r.ids.length} />
            <button className="main" onClick={() => act({ do: 'resume' })}>{T.resume}</button>
            <button className="text" onClick={() => { const before = s; act({ do: 'discard' }); toast({ text: T.discarded, label: T.undo, run: () => act({ do: 'restore', state: before }) }) }}>{T.discard}</button>
          </>
        ) : (
          <>
            <h2>{T.startTitle}</h2>
            <p>{T.startText(upNext.unit, upNext.title)}</p>
            <Cells scores={[]} />
            <button className="main" onClick={() => start(upNext.number)}>{T.startRound}</button>
            {s.settings.pomodoro > 0 && s.focus.ms > 0 && !focusDone(s) && <p className="under">{T.focusSoFar(Math.floor(s.focus.ms / 60_000), s.settings.pomodoro)}</p>}
          </>
        )}
      </section>
      <div className="gap"><Segments label={T.units} value={s.track} options={[['course', T.course], ['interview', T.interview]]} onPick={(track) => act({ do: 'track', track })} /></div>
      <ul className="rows">
        {units.map((l) => {
          const open = isOpen(s, l.number)
          const best = s.best[l.number]
          return (
            <li key={l.number}>
              <button className="row" onClick={() => setShown(l)}>
                <span className={open ? 'tile open' : 'tile'}>{l.unit.split(' ')[1]}</span>
                <span className="grow">{l.title}<small>{best ? T.best(best.score, clock(best.ms)) : open ? T.notPlayed : T.locked}</small></span>
                <Icon name={open ? 'next' : 'lock'} />
              </button>
            </li>
          )
        })}
      </ul>
      <footer>{T.footer}</footer>
      {shown && (
        <Sheet title={`${shown.unit}: ${shown.title}`} onClose={() => setShown(null)}>
          {!isOpen(s, shown.number) && <p>{T.unlockHow(LEVELS[shown.number - 2]!.unit)} {T.unlockCount(Math.min(2, s.goodRounds[shown.number - 1] ?? 0), gotOnce(s, shown.number - 1), Object.keys(LEVELS[shown.number - 2]!.concepts).length)}</p>}
          {isOpen(s, shown.number) && (r
            ? <button className="main" onClick={() => { setShown(null); act({ do: 'resume' }) }}>{T.resume}</button>
            : <button className="main" onClick={() => { setShown(null); start(shown.number) }}>{T.startRound}</button>)}
          <h3>{T.unitHolds}</h3>
          <ul className="plain">{Object.entries(shown.concepts).map(([id, name]) => <li key={id}>{name}</li>)}</ul>
        </Sheet>
      )}
    </>
  )
}

/** Five minutes away from the phone. It counts by the real clock, so closing the app is fine. */
function Break() {
  const { s, act } = useApp()
  const [now, setNow] = useState(Date.now)
  useEffect(() => { const id = setInterval(() => setNow(Date.now()), 500); return () => clearInterval(id) }, [])
  const left = s.focus.breakUntil - now
  return (
    <>
      <h2>{left > 0 ? T.breakTitle : T.breakOver}</h2>
      <p>{left > 0 ? T.breakText : T.breakOverText}</p>
      {left > 0 && <p className="countdown" role="timer">{clock(left + 999)}</p>}
      <button className="main" onClick={() => act({ do: 'break', until: 0 })}>{left > 0 ? T.skipBreak : T.backToIt}</button>
    </>
  )
}
