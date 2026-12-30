import { useState } from 'react'
import { conceptName, lessonOf } from '../bank'
import type { Lesson, Level } from '../bank/schema'
import { Code } from '../code'
import { T } from '../strings'
import { Icon, Sheet } from '../ui'

export function LessonText({ lesson }: { lesson: Lesson }) {
  return (
    <div className="lesson">
      <p>{lesson.text}</p>
      {lesson.figure && <pre className="python figure">{lesson.figure}</pre>}
      {lesson.code && <><h3>{T.example}</h3><Code code={lesson.code} /><h3>{T.prints}</h3><pre className="prints">{lesson.prints}</pre></>}
    </div>
  )
}

export const LessonSheet = ({ of, onClose }: { of: string; onClose: () => void }) => (
  <Sheet title={conceptName(of)!} onClose={onClose}><LessonText lesson={lessonOf(of)!} /></Sheet>
)

/** What a unit covers. A concept with a lesson opens it. */
export function ConceptRows({ level }: { level: Level }) {
  const [shown, setShown] = useState<string | null>(null)
  return (
    <>
      <ul className="rows">
        {Object.entries(level.concepts).map(([id, name]) => {
          const key = `${level.number}/${id}`
          return <li key={id}>{lessonOf(key) ? <button className="row" onClick={() => setShown(key)}><span className="grow">{name}</span><Icon name="next" /></button> : <span className="row">{name}</span>}</li>
        })}
      </ul>
      {shown && <LessonSheet of={shown} onClose={() => setShown(null)} />}
    </>
  )
}
