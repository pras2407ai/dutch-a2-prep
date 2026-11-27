# Dutch A2 Prep

A 15-minute-a-day study app for PD and CM to prepare for the Dutch A2 inburgering exams: Reading, Listening, Writing, Speaking and KNM. It's built to the course blueprint, which covers exam formats, 154 modules and the calendar to the March, April and June deadlines.

## How it works

- **Five sections, one per exam.** Each section has modules from A1 to A2, plus optional B1 modules.
- **One module = one session:** a tutorial, practice, then a 5-question quiz in the real exam's format. 4 of 5 correct unlocks the next module. A failed quiz shows what you missed, then gives a fresh set of questions.
- **The Today card** follows the calendar: Reading and Listening on alternate days until 14 March, then Writing in April, then Speaking and KNM.
- **The PD vs CM board** shows modules passed, streaks and this week's quiz average, synced through Supabase.
- **Works offline.** Lessons and audio are cached on the phone after the first visit. Results wait in a queue and sync when you're back online.

## Install on iPhone

Open the site in Safari, tap **Share**, then **Add to Home Screen**.

## Project layout

| Path | What it is |
| --- | --- |
| `index.html`, `styles.css` | App shell |
| `js/course.js` | Sections, units and modules from the blueprint, the calendar, and `AVAILABLE` (modules with content) |
| `js/app.js` | Screens: welcome, today, section, module flow, board, settings |
| `js/store.js` | Progress saved on the phone |
| `js/sync.js` | Supabase REST calls for the shared board |
| `js/audio.js` | Plays `audio/*.mp3` when present, otherwise the phone's Dutch voice |
| `js/speech.js` | Pronunciation check with Dutch speech recognition |
| `content/modules/<id>.json` | One file per module: tutorial, practice, quiz pool |
| `supabase/schema.sql` | Board tables and the two functions that write to them |
| `sw.js` | Offline caching |

## Adding a module

1. Write `content/modules/<module-id>.json`, using `listening-a1-01.json` as the model. The quiz pool needs at least 10 questions, so a retry gets a fresh set.
2. Add the id to `AVAILABLE` in `js/course.js`.

## Shared board

The board runs on the Supabase project "Dutch A2 Prep" (eu-central-1), set up from `supabase/schema.sql`. `js/config.js` holds its URL and publishable key. To rebuild it elsewhere:

1. Create a Supabase project and run `supabase/schema.sql`.
2. Set the household code with the `insert into household …` line at the end of the schema.
3. Put the project URL and publishable key in `js/config.js`.

If `js/config.js` is left empty, the app keeps progress on each phone only.

## Hosting

The site is static, with no build step. GitHub Pages serves it from the `main` branch root at https://pras2407ai.github.io/dutch-a2-prep/.
