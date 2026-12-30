import { useState } from 'react'
import { LEVELS } from '../bank'
import type { Level } from '../bank/schema'
import { clock } from '../round'
import { isOpen, useApp } from '../store'
import { T } from '../strings'
import { Cells, Icon, Sheet } from '../ui'

export function Home() {
  const { s, act, toast, start } = useApp()
  const [shown, setShown] = useState<Level | null>(null)
  const r = s.round
  // The furthest open unit. With every unit open, the first one without two good rounds.
  const upNext = LEVELS.find((l) => isOpen(s, l.number) && (s.goodRounds[l.number] ?? 0) < 2) ?? LEVELS.at(-1)!
  return (
    <>
      <section className="hero">
        {r ? (
          <>
            <p>{T.leftOff}</p>
            <h2>{LEVELS[r.level - 1]!.unit}, {T.questionOf(r.index + 1, r.ids.length).toLowerCase()}</h2>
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
          </>
        )}
      </section>
      <h2>{T.units}</h2>
      <ul className="rows">
        {LEVELS.map((l) => {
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
          {!isOpen(s, shown.number) && <p>{T.unlockHow(LEVELS[shown.number - 2]!.unit)} {T.unlockCount(s.goodRounds[shown.number - 1] ?? 0)}</p>}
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
