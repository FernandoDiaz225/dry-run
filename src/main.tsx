import '@fontsource/figtree/latin-400.css'
import '@fontsource/figtree/latin-600.css'
import '@fontsource/figtree/latin-700.css'
import '@fontsource/jetbrains-mono/latin-400.css'
import '@fontsource/jetbrains-mono/latin-600.css'
import '@fontsource/atkinson-hyperlegible/latin-400.css'
import '@fontsource/atkinson-hyperlegible/latin-700.css'
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { App } from './App'
import { BY_ID } from './bank'
import { keepStorage, load, loadSync } from './db'
import './styles.css'

const [initial, savedSync] = await Promise.all([load(new Set(BY_ID.keys())), loadSync()])
keepStorage()
createRoot(document.getElementById('root')!).render(<StrictMode><App initial={initial} savedSync={savedSync} /></StrictMode>)
