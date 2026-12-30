import { readFileSync } from 'node:fs'
import react from '@vitejs/plugin-react'
import { defineConfig, type Plugin } from 'vite'
import { VitePWA } from 'vite-plugin-pwa'
import { viteSingleFile } from 'vite-plugin-singlefile'
import { parseBank } from './src/bank/schema.ts'

/** Stops the build if the question file breaks the format. */
function validateQuestions(): Plugin {
  const path = 'src/questions/bank.json'
  return {
    name: 'validate-questions',
    buildStart() {
      this.addWatchFile(path)
      const { levels, questions } = parseBank(JSON.parse(readFileSync(path, 'utf8')))
      console.log(`Questions OK: ${questions.length} in ${levels.length} units`)
    },
  }
}

export default defineConfig(({ mode }) => ({
  build: { target: 'es2022' },
  // "npm run dev" serves the app only. Run "npm run dev:api" beside it to try sync.
  server: { proxy: { '/api': 'http://localhost:8787' } },
  plugins: [
    react(),
    validateQuestions(),
    VitePWA({
      // "preview" mode packs the app into one HTML file for quick phone checks, without offline support.
      disable: mode === 'preview',
      registerType: 'prompt',
      includeAssets: ['apple-touch-icon.png', 'favicon.svg'],
      workbox: { importScripts: ['sw-heal.js'], globIgnores: ['sw-heal.js'], navigateFallbackDenylist: [/^\/api\//], globPatterns: ['**/*.{js,css,html,woff2,svg,png}'] },
      manifest: {
        name: 'Dry Run', short_name: 'Dry Run',
        description: 'Practice reading code: trace it, find the bug, name the Big O.',
        display: 'standalone', orientation: 'portrait', start_url: '/', scope: '/',
        background_color: '#123c46', theme_color: '#ffffff',
        icons: [
          { src: 'icon-192.png', sizes: '192x192', type: 'image/png' },
          { src: 'icon-512.png', sizes: '512x512', type: 'image/png' },
          { src: 'icon-maskable.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
        ],
      },
    }),
    ...(mode === 'preview' ? [viteSingleFile()] : []),
  ],
}))
