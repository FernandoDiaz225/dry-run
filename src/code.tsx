import type { CSSProperties, ReactNode } from 'react'

const TOKENS = /(f?"[^"]*"|f?'[^']*'|#.*)|\b(def|return|if|elif|else|while|for|in|not|and|or|is|break|continue|class|import|from|global|None|True|False)\b|\b(\d+)\b|\b([a-zA-Z_]\w*)(?=\()/g

/** One line of Python with light coloring. */
export function Line({ text }: { text: string }) {
  const out: ReactNode[] = []
  let at = 0
  for (const m of text.matchAll(TOKENS)) {
    if (m.index > at) out.push(text.slice(at, m.index))
    const kind = m[1] ? 'text' : m[2] ? 'key' : m[3] ? 'number' : 'name'
    out.push(<span key={m.index} className={`c-${kind}`}>{m[0]}</span>)
    at = m.index + m[0].length
  }
  out.push(text.slice(at))
  return <>{out}</>
}

/** Lets the stylesheet pick a size at which the longest line fits. */
export const columns = (lines: readonly string[]) => ({ '--cols': Math.max(...lines.map((l) => l.length)) }) as CSSProperties

export function Code({ code }: { code: string }) {
  const lines = code.split('\n')
  return <pre className="python" tabIndex={0} style={columns(lines)}><code>{lines.map((l, i) => <span key={i}><Line text={l} />{'\n'}</span>)}</code></pre>
}
