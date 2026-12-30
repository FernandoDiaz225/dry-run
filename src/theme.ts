/** Every color in the app. Components use the CSS variables made from these and never their own. */
export const THEMES = {
  light: {
    bg: '#ffffff', raised: '#eef4f3', ink: '#10211f', dim: '#4c5f5c', line: '#7d908c',
    accent: '#ff8b5e', onAccent: '#2a0f03', hero: '#123c46', onHero: '#ffffff', heroDim: '#bcd4d8',
    good: '#0b6640', goodBg: '#dff4e9', warn: '#ab1f1a', scrim: '#000000a0',
    codeKey: '#0a5a78', codeText: '#7c4400', codeNumber: '#8d2468', codeName: '#3c46ad',
  },
  dark: {
    bg: '#0f191b', raised: '#1a292c', ink: '#eef5f4', dim: '#a8bbb9', line: '#6f8582',
    accent: '#ff8b5e', onAccent: '#2a0f03', hero: '#19414b', onHero: '#ffffff', heroDim: '#bcd4d8',
    good: '#74dda9', goodBg: '#123428', warn: '#ffa29a', scrim: '#000000c0',
    codeKey: '#7ed0e8', codeText: '#f2c37e', codeNumber: '#f2a6d2', codeName: '#b6bfff',
  },
} as const

export type ThemeName = keyof typeof THEMES
export type ThemeChoice = 'auto' | ThemeName
type Color = keyof (typeof THEMES)['light']

/** [text, background] pairs the app uses. A unit test holds each to 4.5:1. */
export const TEXT_PAIRS: [Color, Color][] = [
  ['ink', 'bg'], ['ink', 'raised'], ['dim', 'bg'], ['dim', 'raised'], ['onAccent', 'accent'],
  ['onHero', 'hero'], ['heroDim', 'hero'], ['accent', 'hero'], ['good', 'goodBg'], ['ink', 'goodBg'], ['warn', 'bg'],
  ...(['codeKey', 'codeText', 'codeNumber', 'codeName'] as const).flatMap((c): [Color, Color][] => [[c, 'raised'], [c, 'goodBg']]),
]

export function applyTheme(choice: ThemeChoice) {
  const root = document.documentElement
  const host = root.dataset.theme
  const auto = host === 'light' || host === 'dark' ? host : matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'
  const name = choice === 'auto' ? auto : choice
  for (const [key, value] of Object.entries(THEMES[name])) root.style.setProperty(`--${key}`, value)
  root.style.colorScheme = name
  document.querySelector('meta[name="theme-color"]')?.setAttribute('content', THEMES[name].bg)
}
