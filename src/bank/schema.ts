import { z } from 'zod'

const text = z.string().trim().min(1)
const position = z.int().min(0)

const common = {
  /** "u3-stack-1b": unit 3 ("u3.1" for unit 3.1, "i3" for interview set 3), concept "stack", first template, second version. */
  id: z.string().regex(/^[ui]\d+(\.\d+)?-[a-z]+-\d+[a-h]$/),
  /** Versions of the same question with other numbers share a family. */
  family: text,
  level: z.int().min(1),
  concept: text,
  difficulty: z.int().min(1).max(3),
  question: text,
  /** One small nudge. It never names the answer. */
  hint: text,
  explanation: text,
  /** A drawing in plain characters, such as a tree. */
  figure: z.string().optional(),
}

const pick = {
  ...common,
  code: z.string().optional(),
  options: z.array(text).length(4),
  answer: z.array(position).length(1),
}

export const questionSchema = z.discriminatedUnion('kind', [
  /** What does this print? */
  z.strictObject({
    ...pick, kind: z.literal('output'), code: z.string(),
    /** What the variables held each time Python reached the loop. */
    trace: z.strictObject({ names: z.array(text).min(1), rows: z.array(z.array(z.string())).min(1) }).optional(),
  }),
  z.strictObject({ ...pick, kind: z.literal('choice') }),
  /** Tap the wrong line. */
  z.strictObject({ ...common, kind: z.literal('bug'), code: z.string(), answer: z.array(position).length(1), fix: text, result: text }),
  /** Put the lines in order. Any order in `valid` is right; `answer` is the one to show. */
  z.strictObject({
    ...common, kind: z.literal('order'), head: text, lines: z.array(z.string()).min(3).max(7),
    answer: z.array(position), valid: z.array(z.array(position)).min(1),
  }),
]).superRefine((q, ctx) => {
  const fail = (path: string, message: string) => ctx.addIssue({ code: 'custom', path: [path], message })
  if ('options' in q && new Set(q.options).size !== 4) fail('options', 'Options must all be different')
  if ('options' in q && !q.options[q.answer[0]!]) fail('answer', 'There is no such option')
  if (q.kind === 'bug' && !q.code.split('\n')[q.answer[0]!]?.trim()) fail('answer', 'There is no such line')
  if (q.kind === 'order' && !q.valid.some((v) => sameOrder(v, q.answer))) fail('valid', 'The shown order must be one of the right ones')
})

const lessonSchema = z.strictObject({
  text, code: text.optional(),
  /** What the example prints. */
  prints: text.optional(),
  figure: z.string().optional(),
})
const levelSchema = z.strictObject({
  /** Saved progress uses this number, so it never changes. The order of the course is the order in the file. */
  number: z.int().min(1), track: z.enum(['course', 'interview']), title: text, unit: text,
  concepts: z.record(z.string(), text), lessons: z.record(z.string(), lessonSchema),
})

export type Question = z.infer<typeof questionSchema>
export type Level = z.infer<typeof levelSchema>
export type Lesson = z.infer<typeof lessonSchema>

export const sameOrder = (a: readonly number[], b: readonly number[]) => a.length === b.length && a.every((x, i) => x === b[i])

/** Checks everything tools/build.py wrote, or throws. */
export function parseBank(file: unknown): { levels: Level[]; questions: Question[] } {
  const result = z.strictObject({ levels: z.array(levelSchema), questions: z.array(questionSchema) }).safeParse(file)
  if (!result.success) throw new Error(`bank.json is not valid:\n${z.prettifyError(result.error)}`)
  const { levels, questions } = result.data
  if (new Set(questions.map((q) => q.id)).size !== questions.length) throw new Error('Two questions share an id')
  const byNumber = new Map(levels.map((l) => [l.number, l]))
  if (byNumber.size !== levels.length) throw new Error('Two levels share a number')
  levels.forEach((l) => {
    for (const c of Object.keys(l.lessons)) if (!Object.hasOwn(l.concepts, c)) throw new Error(`${l.unit} has a lesson for "${c}", which is not a concept`)
    for (const c of Object.keys(l.concepts)) if (!questions.some((q) => q.level === l.number && q.concept === c)) throw new Error(`${l.unit} has no question for "${c}"`)
  })
  const lost = questions.find((q) => !Object.hasOwn(byNumber.get(q.level)?.concepts ?? {}, q.concept))
  if (lost) throw new Error(`${lost.id} has an unknown concept`)
  return { levels, questions }
}
