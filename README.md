# Tagesplan Deutsch

**A German course that plans your day for you.** Tell it how many hours you have this week. It decides what you study each day, from A1 to B2: vocabulary, grammar, videos, reading, speaking and writing. All of it opens inside the app or links straight to the right lesson.

![Today's plan](assets/today.png)

## What it does

- **Plans each day from your weekly hours.** Set 10 h this week and 20 h next week, and each day's plan and the finish date for each level adjust.
- **No pile-ups.** Missed a day? The work moves to your next study day instead of doubling up tomorrow. On a noisy train? Press **Not now** on a task and the next one moves up.
- **Reviews never take over.** Flashcards are capped at a quarter of the day's time, so new lessons always move forward.
- **Complete A1 course built in.** 12 units, each with 28 words, a grammar lesson with drills, speaking and writing tasks, and a unit check.
- **A2 → B2 roadmap.** 30 more units. When you run the app inside Claude, Claude writes each unit's words, grammar and exercises the first time you open it, then saves them.
- **Flashcards that come back on a schedule.** Each word returns after 1, 2, 4, 8, 16… days, so you see it again just before you'd forget it. You recall the German **with article and plural**, nouns are colour-coded by gender, and every word has audio (with a slow mode).
- **Real resources:** DW *Nicos Weg* episodes, Easy German, Learn German with Anja, Goethe word lists and practice tests, nachrichtenleicht.
- **AI tutor** (inside Claude): corrects your speaking and writing, shows how a native would say it, writes reading texts at your level, and answers questions.
- **Placement test for the "stuck in the middle" learner.** Words and grammar are tested separately, so you can learn B1 words while grammar starts at A2. No more starting from "hallo".
- **Test out** of single units you already know.

| Week planner | Grammar + drills | Dark mode |
|---|---|---|
| ![](assets/week.png) | ![](assets/grammar.png) | ![](assets/mobile-dark.png) |

## Try it

There are two ways to use it:

| | Browser version | Inside Claude (full version) |
|---|---|---|
| Planner, A1 course, flashcards, audio | ✓ | ✓ |
| AI feedback, A2–B2 units, tutor | – | ✓ |
| Progress saved | in your browser | to your Claude account |
| Install as a Mac app | – | ✓ (Claude desktop app) |

**Browser version:** open the live page at **https://vedantparashar.github.io/TagesPlan-Deutsch/**. You can also download `TagesPlan-Deutsch-vX.html` from the [latest release](../../releases/latest) and open it in Chrome or Safari.

**Full version in your own Claude:** see **[ADD-TO-CLAUDE.md](ADD-TO-CLAUDE.md)**. It takes about 2 minutes.

> The AI features run on Claude's built-in app platform (artifacts). They don't work with other AI assistants. The browser version without AI works anywhere.

## Your progress & updates

Your progress is kept **separate from the app file**, so updating never resets it:

- **Inside Claude:** progress is saved to your Claude account. Republishing a new version keeps it automatically.
- **GitHub Pages link:** progress stays in your browser, because the address never changes between versions.
- **Downloaded file:** browsers may treat each new file as a different app. Before updating, use **Woche → Save progress file**, then open the new version and click **Load progress file**.

The progress file is plain JSON (`tagesplan-progress-YYYY-MM-DD.json`). It also lets you move to another computer.

## Versions

Every release is listed in [CHANGELOG.md](CHANGELOG.md) and on the [Releases page](../../releases). Releases are automatic: bumping the version in `src/index.html` and pushing to `main` publishes a new release with the app file attached. The app shows its version under **Woche → Backup**.

## Project structure

```
src/index.html        the app (HTML, CSS, JS)
src/curriculum.json   course content: levels, units, vocab, grammar, drills, resources
tools/build.py        builds the single-file version
PROMPT.txt            prompt for building a similar app with any AI
docs/index.html       built file served by GitHub Pages
```

Build after changing anything in `src/`:

```
python3 tools/build.py
```

## Build your own

Want something similar for another language, or built with another AI? **[PROMPT.txt](PROMPT.txt)** is a ready-made prompt you can paste into Claude, ChatGPT, Gemini or similar. Edit the bracketed parts first. Results vary by AI; no guarantees.

## Contributing

Issues and pull requests are welcome, for example corrections to German content, new units, or better resources. Please keep course content original: link to outside material instead of copying it.

## License

[MIT](LICENSE) © 2026 Vedant Parashar. You're free to use, copy, modify and share this, as long as the license notice stays in.

All vocabulary, grammar explanations and exercises in this repo were written for this project. Outside resources (DW, Goethe-Institut, Easy German, YouTube channels and others) are only **linked**. They belong to their owners and aren't covered by this license.
