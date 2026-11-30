# Changelog

All notable changes to Tagesplan Deutsch. Versions follow `MAJOR.MINOR.PATCH`:
- **MAJOR**: big changes, such as a new course structure, or changes that could affect saved progress
- **MINOR**: new features or new content (for example new units or a new practice type)
- **PATCH**: fixes and small improvements

## [1.3.0] – 2026-11-30

### Added
- **Placement test** (10–15 min) that checks **words and grammar separately**. Each level stops by itself when it gets too hard, and an "I don't know" option keeps guessing out of the result.
  - Words: 10 per level, A1 → B2. Pass with 70% to move up.
  - Grammar: one question per key grammar point, A1 → B2, so the result points to an exact unit (for example A2 Unit 3, two-way prepositions). Pass with 80% to move up.
  - Shows "weak spots": grammar points you missed in levels you otherwise passed.
- **Two learning tracks.** Word lessons and grammar/skills lessons can be at different levels, for example B1 words with A2 grammar. Each day mixes both (about a quarter words).
- Today shows both positions ("grammar: A2 Unit 3 · words: B1 Unit 1"); the Course map marks "grammar here" and "words here".
- First-run card on Today for people who aren't beginners; "Take / Retake placement test" in the Course tab.

### Notes
- Lessons skipped by the test are marked as placed, not deleted. Retaking the test resets only those, and lessons you really finished stay finished.

 – 2026-11-30

### Added
- **"Not now" button** on every task: it leaves today's plan and comes first on your next study day. The next task moves up, and "Bring back" undoes it.
- **Self-check list** for speaking and writing (new words, verb position, noun genders and cases, unit grammar, re-reading or listening back). Ticking all of it finishes the task even without Claude, so the browser version is no longer stuck on these tasks.
- **Gender colours** for nouns: der blue, die red, das green, in word lists, flashcards and the word search.
- **Slow audio** toggle in the top bar (about 0.7× speed).

### Changed
- Flashcard review now shows the English and asks for the German, **with article and plural**, and suggests Hard or Again if the gender was wrong.
- **Reviews are capped** at a quarter of the day's time (max 40 cards), most overdue first. After a busy week, flashcards no longer push out new lessons; the rest wait until the next day.
- PROMPT.txt: builds in turns (app + Unit 1 first, then units one or two at a time), keeps special letters (schon ≠ schön), and adds the review cap, "Not now", the self-check and progress files.

 – 2026-11-30

### Fixed
- Removed the highlight behind vocabulary words entirely. Words now show as plain bold text, easy to read in light and dark mode.

## [1.1.0] – 2026-11-26

### Added
- **Progress file:** "Save progress file" downloads all your progress (tasks done, flashcards, hours, scores) as a separate `.json` file. "Load progress file" restores it in any version, on any computer.
- When the app has no progress yet, it offers to load a progress file ("Coming from an older version?").
- Reminder to save a progress file when progress only lives in the browser and the last backup is a week old or more.
- Saved progress is upgraded automatically when the data format changes, so new versions continue where you left off.

### Changed
- The Backup card is now "Your progress", showing where progress is stored and the date of the last file.

 – 2026-11-26

### Fixed
- Vocabulary words were hard to read in dark mode because of the yellow highlight. The highlight is now a soft band under the word, and readable in both themes.

## [1.0.0] – 2026-11-26

First release.

### Added
- Daily planner driven by weekly study hours, with separate settings for this week and next week.
- Study-day switches (turn off days you can't study).
- Missed work moves to your next study day instead of piling up.
- Finish-date estimates for A1, A2, B1 and B2 at the current weekly pace.
- 7-day preview and a 6-week history of target vs. actual hours.
- Complete A1 course: 12 units, each with 28 words, a grammar lesson, 8 drills, speaking and writing tasks, and a unit check.
- A2, B1 and B2 roadmap (30 units). Inside Claude, each unit's content is generated the first time it's opened and then saved.
- Flashcards that return after 1, 2, 4, 8, 16… days, with keyboard shortcuts (space = show, 1–4 = grade).
- Audio for every German word and example sentence.
- Links to DW Nicos Weg episodes, Easy German, Learn German with Anja, Goethe A1 word list and practice test, nachrichtenleicht and tagesschau in Einfacher Sprache.
- Claude features: speaking and writing correction, model answers, reading texts at your level, and the "Frag Claude" tutor.
- "Test out" of units you already know.
- Saves progress to your Claude account, with a browser fallback, plus backup copy and restore.
- Install as a Mac app from the Claude desktop app.
- Light and dark mode; works on phone, tablet and desktop.
- Open source under the MIT License.
- PROMPT.txt: a prompt for building a similar app with any AI assistant.
