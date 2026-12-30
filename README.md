# Dry Run

A phone game for learning to read code. I built it to study for CodePath's TIP102 (data structures and algorithms in Python) away from the keyboard. A dry run means working through code by hand, line by line.

![Home, a question, the result and the break](docs/screens.png)

## What it does

- **Rounds of 7 questions, no typing.** Say what the code prints, tap the wrong line, put lines in order, name the pattern or the Big O.
- **Pomodoro.** Rounds fill 20 minutes of focus, then the app offers a 5 minute break. It never cuts a round short.
- **Picks what you need next.** Each round mixes new concepts, ones you missed (oldest first) and a review of something you know. A concept is mastered after two clean rounds, and a miss takes that away.
- **Review at growing distances.** A review round takes your misses first, then concepts that are due after 1, 3, 7, 21 and 60 days.
- **Shows the work.** Loop questions come with a trace table of every variable.
- **Works offline and syncs without accounts.** A private code links devices, and nothing is lost when both were used offline.

675 questions from 471 templates.

- **Course:** 12 units, from Python basics to dynamic programming.
- **Interview:** 9 sets: Big O, patterns, SQL, OOP and design, networking, operating systems, reading code, system design, and Git, testing, Python and Go.

### Why it works without writing code

The app is for a phone, so it uses exercises that do not need a keyboard and have research behind them. Putting scrambled lines in order (Parsons problems) is reported to [take less time than writing code, with similar learning](https://scholars.duke.edu/publication/1591855). Skill in tracing code [goes along with skill in writing it](https://opus.lib.uts.edu.au/citation/handle/10453/10806). Testing yourself and spreading practice out were the [two best rated study methods of ten](https://scholars.duke.edu/publication/954654).

## No answer is typed by hand when code can give it

`tools/engine.py` turns short Python templates into questions and checks them:

- **What does this print?** The snippet is run to get the answer. Wrong options come from running versions with a typical mistake, such as starting at 1 instead of 0. The trace table is recorded with `sys.settrace`.
- **Find the bug.** The broken code must fail a test, and the fix must pass it.
- **Put the lines in order.** Every possible order is run, and every order that works is accepted.
- **SQL.** Queries run on a small SQLite database, and clause order is checked by running every order.
- **Big O.** Where the work happens in plain Python, executed lines are counted at two input sizes to confirm the growth.

Plain multiple-choice questions, memory use, and the cost of built-ins like `sort` cannot be checked this way, so those were written and read over by hand. The questions were drafted with AI help.

GitHub Actions runs the engine again on every push and fails if the saved questions do not match.

## How it is built

React, TypeScript, Vite, Dexie (IndexedDB), Zod, a Workbox service worker, and a Cloudflare Worker with a D1 (SQLite) database for sync.

- `tools/units_a.py`, `tools/units_b.py` and `tools/interview.py` hold the questions. `src/questions/bank.json` is made from them.
- `src/round.ts` picks questions and scores them. Plain functions, tested without a browser.
- `src/progress.ts` keeps progress as a list of finished rounds and works everything else out from it. Two devices are combined by joining their lists, so the order never matters.
- `src/sync.ts` and `worker/index.ts` are the two ends of sync. Each save carries the version it started from. If another device saved first, the API answers 409 and the app loads, combines and tries again. The sync code has 100 random bits and is stored only as a SHA-256 hash.
- `src/store.ts` is one reducer that holds the whole app state.
- `src/theme.ts` holds every color and `src/strings.ts` every word. Tests check contrast (WCAG AA) and unused words.

## Run it

    npm install
    npm run dev            # open the app
    npm test               # logic, questions, contrast
    npm run questions      # after editing the files in tools/ (needs Python 3.13)
    npx playwright install # once, before the phone tests
    npm run test:phone
    npm run setup:sync     # once: creates the database on Cloudflare

Pushing to `main` deploys the app once the repo is connected in Cloudflare.

## Notes

All questions are original. Not affiliated with or endorsed by CodePath.
