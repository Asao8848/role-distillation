# Versioning cheatsheet

When to bump what, when to invalidate anchors, when to lock.

## Semver for characters (non-standard, but useful)

```
0.x.y  draft, freely mutable
1.0.0  first lock, no more 0.x
1.x.y  post-lock, requires explicit user unlock
```

## When to bump 0.x.0 (new section / new field)

- Adding a new field to `profile.yaml` (e.g. "we now track waist
  circumference")
- Adding a new section to `profile.md` (e.g. "we now have a
  signature scent")
- Adding a new marker (e.g. "we now know about her left ankle
  tattoo")
- Adding a new tier (A→A+B if you split a tier in two)
- Adding a new scene file

## When to bump 0.x.y (number fix / description refinement)

- Fixing a typo that doesn't change a number
- Refining an adjective that doesn't change a feature
- Adding a 6th anchor view that wasn't in v1 (e.g. "we want a hands
  closeup now")
- Adjusting a tier's accessory without changing the tier identity
  (e.g. "black blazer" → "navy blazer" in Tier A)

## When to NOT bump

- Fixing typos in `CHANGELOG.md` itself
- Fixing typos in `GENERATION.md` (no character change)
- Reformatting markdown / YAML indentation
- Adding a comment

## When to bump 1.0.0 (lock)

- User explicitly says "lock it" / "v1.0" / "this is the final form"
- All `待确认` items in `profile.md` §7 are resolved
- All 6 anchors are approved
- No outstanding user revisions

On lock:

1. Set `status: locked` in `profile.yaml`
2. Set `frozen_at: <ISO timestamp>`
3. Add a `[1.0.0]` entry to `CHANGELOG.md` with the lock date
4. **Stop generating anchors** — `v1.0` is the canonical anchor set
   until explicit unlock

## When to bump 1.x.0 (post-lock change)

Only after the user explicitly unlocks. Don't assume the lock is
soft. "Can you change X?" is a request, not an unlock.

After unlock + change + re-lock:

1. Bump to `1.1.0` (or appropriate 1.x.0)
2. **Invalidate anchors** — the old anchors may not reflect the new
   profile. Move them to `assets/anchors/v1.0/` (keep for history),
   generate a fresh set at `assets/anchors/v1.1/`
3. Update `CHANGELOG.md` with the post-lock change
4. Re-lock if appropriate (or stay unlocked if more changes coming)

## When to invalidate anchors (without version bump)

If you generate anchors and find they don't match the profile (drift
detection), the anchors are wrong, not the profile. Fix by:

1. Re-running the full anchor set with the same `base_seed` and
   updated prompt
2. Overwriting the existing `v1.0/` directory (it's still v1.0, the
   profile didn't change)
3. Updating `GENERATION.json` to record the regen

Don't bump version for "we just regenerated the same anchors".

## Multiple profile variations (advanced — avoid unless needed)

If you genuinely have two different versions of the character that
the user wants to keep around (e.g. "young the character" vs "mature Lin
Wan"), **don't** use versioning for this. Use:

- Two separate skill directories: `example-project-young/` and `example-project-mature/`
- Or one skill with a `variations` field in `profile.yaml`

The version number is for **revision history of one character**, not
for **multiple characters in one directory**.

## CHANGELOG.md format

Keep-a-Changelog. Categories within an entry:

- `### Added` — new fields, new files, new tiers, new scenes
- `### Changed` — field renames, number changes, description refinements
- `### Removed` — fields, files, tiers, scenes deleted
- `### Fixed` — typo corrections that don't change character
- `### Locked` — first 1.0.0 entry
- `### Unlocked` — explicitly noted unlock events

Example:

```markdown
## [1.1.0] - 2026-06-15
### Changed
- Tier A: navy blazer (was black)
### Added
- Scene: outdoor-day.md
### Unlocked
- 2026-06-15 user explicit unlock
```
