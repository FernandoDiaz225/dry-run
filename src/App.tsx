import { type ReactNode, useEffect, useLayoutEffect, useMemo, useReducer, useRef, useState } from 'react'
import { BANK, LEVELS } from './bank'
import { type Saved, save } from './db'
import { startOffline } from './pwa'
import { clock, newRound } from './round'
import { Home } from './screens/Play'
import { Progress } from './screens/Progress'
import { Review } from './screens/Review'
import { ResultScreen, RoundScreen } from './screens/Round'
import { Settings } from './screens/Settings'
import { Ctx, type State, type Tab, type Toast, isOpen, progressOf, reduce } from './store'
import { T } from './strings'
import { useSync } from './sync'
import { applyTheme } from './theme'
import { Icon } from './ui'

const TABS: [Tab, string][] = [['play', T.tabPlay], ['progress', T.tabProgress], ['review', T.tabReview]]

export function App({ initial, savedSync }: { initial: State; savedSync: Saved }) {
  const [s, act] = useReducer(reduce, initial)
  const [settings, setSettings] = useState(false)
  const [toast, setToast] = useState<Toast | null>(null)
  const progress = useMemo(() => progressOf(s), [s.log, s.erasedAt])
  const sync = useSync(savedSync, progress, (merged) => act({ do: 'merge', progress: merged }))
  const bar = useBarHeight()
  const start = (level: number) => act({ do: 'start', round: newRound(BANK, level, LEVELS.map((l) => l.number).filter((n) => isOpen(s, n)), s) })
  const r = s.round
  const ticking = !!r && !r.paused && s.view === 'round'

  useEffect(() => void save(s), [s])

  // Tells the script in index.html that every file loaded.
  useEffect(() => { window.dispatchEvent(new Event('app-ready')) }, [])

  useEffect(() => startOffline((update) => setToast({ text: T.updateReady, label: T.updateNow, run: update, stay: true })), [])

  useLayoutEffect(() => {
    const root = document.documentElement
    root.dataset.size = s.settings.size
    root.dataset.font = s.settings.font
    const apply = () => applyTheme(s.settings.theme)
    apply()
    const media = matchMedia('(prefers-color-scheme: dark)')
    media.addEventListener('change', apply)
    const host = new MutationObserver(apply)
    host.observe(root, { attributes: true, attributeFilter: ['data-theme'] })
    return () => { media.removeEventListener('change', apply); host.disconnect() }
  }, [s.settings.size, s.settings.font, s.settings.theme])

  useEffect(() => {
    if (!ticking) return
    let last = performance.now()
    const tick = () => { const now = performance.now(); act({ do: 'tick', ms: now - last, at: Date.now() }); last = now }
    const id = setInterval(tick, 500)
    return () => { clearInterval(id); tick() }
  }, [ticking])

  // The phone may close the app in the background at any time, so leaving always pauses.
  useEffect(() => {
    const leave = () => document.visibilityState === 'hidden' && act({ do: 'pause' })
    document.addEventListener('visibilitychange', leave)
    return () => document.removeEventListener('visibilitychange', leave)
  }, [])

  useEffect(() => {
    if (!toast || toast.stay) return
    const id = setTimeout(() => setToast(null), 6000)
    return () => clearTimeout(id)
  }, [toast])

  return (
    <Ctx.Provider value={{ s, act, start, sync, toast: setToast }}>
      <div className="app">
        <Pane name="play" on={s.tab === 'play' && s.view === 'home'} title={T.appName} onSettings={() => setSettings(true)}><Home /></Pane>
        {s.tab === 'play' && s.view === 'round' && r && <RoundScreen />}
        {s.tab === 'play' && s.view === 'result' && s.result && <ResultScreen result={s.result} />}
        <Pane name="progress" on={s.tab === 'progress'} title={T.tabProgress} onSettings={() => setSettings(true)}><Progress /></Pane>
        <Pane name="review" on={s.tab === 'review'} title={T.tabReview} onSettings={() => setSettings(true)}><Review /></Pane>
        <div className="bar" ref={bar}>
          {r && s.tab !== 'play' && (
            <button className="mini" onClick={() => act({ do: 'resume' })}>
              <span className="grow">{T.questionOf(r.index + 1, r.ids.length)}<small>{clock(r.elapsedMs)}</small></span><b>{T.resume}</b>
            </button>
          )}
          <nav>
            {TABS.map(([tab, name]) => (
              <button key={tab} aria-current={s.tab === tab ? 'page' : undefined} onClick={() => act(tab === s.tab && tab === 'play' ? { do: 'home' } : { do: 'tab', tab })}>
                <span><Icon name={tab} filled={s.tab === tab} /></span>{name}
              </button>
            ))}
          </nav>
        </div>
        <div className="toast-area" role="status">
          {toast && <div className="toast"><span className="grow">{toast.text}</span>{toast.run && <button onClick={() => { toast.run?.(); setToast(null) }}>{toast.label}</button>}</div>}
        </div>
      </div>
      {settings && <Settings onClose={() => setSettings(false)} />}
    </Ctx.Provider>
  )
}

/** A tab's screen. It stays mounted while hidden, and its scroll position is saved. */
function Pane({ name, on, title, onSettings, children }: { name: string; on: boolean; title: string; onSettings: () => void; children: ReactNode }) {
  const ref = useRef<HTMLElement>(null)
  const key = `dry-run/scroll/${name}`
  useLayoutEffect(() => { try { ref.current?.scrollTo(0, Number(localStorage.getItem(key)) || 0) } catch { /* start at the top */ } }, [key])
  return (
    <main ref={ref} className="pane" data-on={on} inert={!on} onScroll={(e) => { try { localStorage.setItem(key, String(e.currentTarget.scrollTop)) } catch { /* not saved */ } }}>
      <div className="top">
        <h1>{title}</h1>
        <button className="round-button" aria-label={T.settings} onClick={onSettings}><Icon name="person" /></button>
      </div>
      <div className="content">{children}</div>
    </main>
  )
}

/** Keeps --bar-h equal to the bottom bar's real height. iPhone home-screen apps can report it wrong at launch. */
function useBarHeight() {
  const ref = useRef<HTMLDivElement>(null)
  useLayoutEffect(() => {
    const el = ref.current!
    const measure = () => document.documentElement.style.setProperty('--bar-h', `${el.getBoundingClientRect().height}px`)
    measure()
    const watch = new ResizeObserver(measure)
    watch.observe(el, { box: 'border-box' })
    const timers = [100, 400, 1000, 2500].map((ms) => setTimeout(measure, ms))
    window.addEventListener('pageshow', measure)
    document.addEventListener('visibilitychange', measure)
    window.visualViewport?.addEventListener('resize', measure)
    return () => {
      watch.disconnect(); timers.forEach(clearTimeout)
      window.removeEventListener('pageshow', measure)
      document.removeEventListener('visibilitychange', measure)
      window.visualViewport?.removeEventListener('resize', measure)
    }
  }, [])
  return ref
}
