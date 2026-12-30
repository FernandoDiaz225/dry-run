import { useRef, useState } from 'react'
import { BY_ID } from '../bank'
import { backupText, download, readBackup, today } from '../db'
import { checkForUpdate } from '../pwa'
import { type Settings as Values, useApp } from '../store'
import { T } from '../strings'
import { SyncSheet, syncText } from './Sync'
import { Icon, Segments, Sheet, Switch } from '../ui'

export function Settings({ onClose }: { onClose: () => void }) {
  const { s, act, toast, sync } = useApp()
  const [syncing, setSyncing] = useState(false)
  const [install, setInstall] = useState(false)
  const file = useRef<HTMLInputElement>(null)
  const v = s.settings
  const set = (change: Partial<Values>) => act({ do: 'set', change })
  const done = (text: string) => { onClose(); toast({ text }) }
  const load = async (picked: File | undefined) => {
    if (!picked) return
    const before = s
    const state = readBackup(await picked.text(), new Set(BY_ID.keys()))
    if (!state) return done(T.restoreBad)
    act({ do: 'restore', state })
    onClose()
    toast({ text: T.restored, label: T.undo, run: () => act({ do: 'restore', state: before }) })
  }
  const more: [string, string, () => void][] = [
    [T.install, T.installText, () => setInstall(true)],
    [T.backup, T.backupText, () => { download(`dry-run-${today()}.json`, backupText(s)); done(T.backupSaved) }],
    [T.restore, T.restoreText, () => file.current?.click()],
    [T.update, T.updateText, () => { checkForUpdate().then((found) => done(found ? T.updateComing : T.updateNone), () => done(T.updateFailed)) }],
  ]
  return (
    <Sheet title={T.settings} onClose={onClose}>
      <button className="row" onClick={() => setSyncing(true)}><span className="grow">{T.sync}<small>{syncText(sync.status, sync.at)}</small></span><Icon name="next" /></button>
      <Switch label={T.unlockAll} text={T.unlockAllText} on={v.unlockAll} onFlip={() => set({ unlockAll: !v.unlockAll })} />
      <h3>{T.pomodoro}</h3>
      <Segments label={T.pomodoro} value={v.pomodoro} options={[[0, T.off], [10, T.minutes(10)], [20, T.minutes(20)], [25, T.minutes(25)]]} onPick={(pomodoro) => set({ pomodoro })} />
      <p className="meta gap">{T.pomodoroText}</p>
      <h3>{T.appearance}</h3>
      <Segments label={T.appearance} value={v.theme} options={[['auto', T.auto], ['light', T.light], ['dark', T.dark]]} onPick={(theme) => set({ theme })} />
      <h3>{T.textSize}</h3>
      <Segments label={T.textSize} value={v.size} options={[['normal', T.sizeNormal], ['large', T.sizeLarge], ['largest', T.sizeLargest]]} onPick={(size) => set({ size })} />
      <h3>{T.font}</h3>
      <Segments label={T.font} value={v.font} options={[['standard', T.fontStandard], ['easy', T.fontEasy]]} onPick={(font) => set({ font })} />
      <h3>{T.more}</h3>
      <input ref={file} type="file" accept="application/json,.json" hidden aria-label={T.restore} onChange={(e) => { void load(e.target.files?.[0]); e.target.value = '' }} />
      <ul className="rows">
        {more.map(([title, text, run]) => <li key={title}><button className="row" onClick={run}><span className="grow">{title}<small>{text}</small></span><Icon name="next" /></button></li>)}
        <li><button className="row warn" onClick={() => { const before = s; act({ do: 'erase', at: Date.now() }); onClose(); toast({ text: T.erased, label: T.undo, run: () => act({ do: 'restore', state: before }) }) }}>{T.erase}</button></li>
      </ul>
      {syncing && <SyncSheet onClose={() => setSyncing(false)} />}
      {install && (
        <Sheet title={T.install} onClose={() => setInstall(false)}>
          <h3>{T.installIphone}</h3>
          <ol className="steps">{T.installIphoneSteps.map((x) => <li key={x}>{x}</li>)}</ol>
          <h3>{T.installAndroid}</h3>
          <ol className="steps">{T.installAndroidSteps.map((x) => <li key={x}>{x}</li>)}</ol>
          <p className="meta">{T.installNote}</p>
        </Sheet>
      )}
    </Sheet>
  )
}
