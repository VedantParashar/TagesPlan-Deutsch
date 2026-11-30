# Tagesplan Deutsch – notes for Claude

Single-file German learning app. Source in `src/` (index.html + curriculum.json); `tools/build.py` embeds the JSON and writes `docs/index.html` (GitHub Pages) and `dist/` (release file, git-ignored).

## Progress data (never break it)
- Progress is stored against unit ids (`a1u1`…) and task keys (`v1`, `nw`, `gr`…). Never rename or reuse them. Add new units with new ids.
- `S.done[taskId]` holds a date, `'testout'` or `'placed'` (skipped by the placement test). Retaking the test removes only `'placed'` entries.
- If the state shape changes, bump `schema` and upgrade old data in `migrate()` in src/index.html. Old progress files must keep loading.

## Releasing a new version
1. Make the change in `src/`.
2. Bump `const VERSION='x.y.z'` in `src/index.html` (MAJOR.MINOR.PATCH rules are at the top of CHANGELOG.md).
3. Add a `## [x.y.z] – YYYY-MM-DD` section to CHANGELOG.md.
4. Run `python3 tools/build.py` and commit `src/`, `docs/`, CHANGELOG.md.
5. Push to `main`. The Release workflow creates the tag and the GitHub release, with the changelog notes and the app file attached. Never create tags or releases by hand.

The user's personal copy runs as a Claude artifact (slug 1cc98d01-ea6c-4f90-8479-2e2ca8d86c52); republish it with the built file after a release if asked.
