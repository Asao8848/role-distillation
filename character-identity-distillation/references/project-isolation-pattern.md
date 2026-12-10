# Project Isolation Pattern

> When and how to split a character-distillation **project** from its
> character-distillation **skill** — the kernel vs project-data split.

## The two layers

| Layer | Lives in | Contains | Mutable? | Reusable? |
|---|---|---|---|---|
| **Character skill (kernel)** | `skills/identity/<slug>/SKILL.md` | Identity, behavior, mechanisms, red lines, "who they are and how they act" | Low frequency (only on real character changes) | Across N projects |
| **Project directory (artifacts)** | `projects/<slug>-distillation/` | profile.md, profile.yaml, anchors, scenes, plans, OVERVIEW, README, CHANGELOG | High frequency (every distillation iteration) | One per project |

A character skill is **reusable infrastructure**. A project directory
is **work in progress** for one specific distillation. Mixing them is
a common mistake — the skill becomes undiffable, the project loses
isolation, and "is this character trait or this week's edit?" becomes
unanswerable.

## When to split

**Always split when** any of these is true:

- The project will produce files that change frequently (anchors,
  scene scripts, prompt recipes)
- The user might run multiple distillation projects that share the
  same character kernel (e.g. one project for visual anchors, one
  for roleplay scenarios, one for prompt-engineering experiments)
- The user has multiple characters that share structure (a series
  of "agents" in the same fictional world)
- The user explicitly says "isolate this" / "don't pollute the
  system" / "put it in a project folder" / "this is its own thing"

**Don't split when**:

- It's a one-shot character for a single story or scene — no need
  for a versioned multi-layer system, just use the skill directly
- The character is itself a tool personality (terse / warm / formal)
  — use `hermes-persona` for SOUL.md-level design
- There's nothing to isolate: the project IS the skill (a
  experimental single-purpose tool that has no separate identity)

## What the skill contains (kernel)

A trimmed `SKILL.md` for a character skill (NOT a project) contains:

- Identity section (name, pronouns, relationship to user, language)
- Linguistic structure (how they speak)
- Answer guidelines (the user's verbatim rules)
- Red lines (what they must not do)
- Optional: special mechanisms (clothing-emotion binding, etc.)
- A "Project data location" section pointing to the project
  directory
- (NO profile.md, NO anchors, NO scenes, NO tiers, NO yaml)

Target size: 1-3 KB.

## What the project directory contains

```
projects/<slug>-distillation/
├── README.md                # Project entry point
├── OVERVIEW.md              # Status, decisions, risk register, time estimates
├── profile.md               # Phase 1 (placeholder + warning, or real)
├── profile.yaml             # Phase 2 (single source of truth)
├── schema.yaml              # Phase 2 (field validation)
├── CHANGELOG.md             # Phase 2 (version log)
├── GENERATION.md            # Phase 3 (image-gen recipe)
├── tiers.md                 # Phase 4 (A/B/C/D)
├── index.md                 # Phase 4 (entry point for OTHER skills)
├── scenes/                  # Phase 4
├── plans/                   # Detailed implementation plans
└── assets/
    ├── anchors/v1.0/
    ├── tier-previews/
    └── scene-renders/
```

Every file in this tree is **project-scoped**. It can be deleted
without affecting the character's kernel identity. It can be versioned
independently. It can be shared with another agent project without
exposing private character kernels.

## How the skill points to the project

Add a "Project data location" section to the character skill:

```markdown
## Project data location

> This skill is the **kernel** (identity + behavior). All
> project-specific artifacts (profile, anchors, scenes, plans)
> live in a dedicated project directory.

**Project directory:** `{HERMES_HOME}\projects\<slug>-distillation\`

**Read on demand** (not auto-injected):
- `profile.md` / `profile.yaml` — what they look like
- `tiers.md` / `scenes/*.md` — what they wear / how they act per context
- `OVERVIEW.md` — current project status
- `plans/*` — concrete implementation plans

**Never stored in this skill directory:**
- photographs of the reference person
- generated anchor / preview / scene images
- per-project CHANGELOG entries
```

## Anti-pattern: project data in the skill

**Symptom:** `skills/identity/<slug>/profile.md` exists. The
character skill file is 8+ KB. The skill's CHANGELOG mentions
project milestones.

**Why it's bad:**
- The skill becomes hard to diff — every project change is also a
  skill change
- The character is no longer portable — extracting the character
  to use in another project means copying project artifacts too
- Bundled / pinned skills get polluted with project content (the
  curator will eventually want to clean these up)
- Prompt caching suffers — the skill is now larger than it needs
  to be, and the kernel rules get buried in project data

**The fix is mechanical:** move the files into the project
directory, leave a pointer in the skill. No content loss, big
hygiene gain.

## Worked example: example-project

| Layer | Path | Contents |
|---|---|---|
| Skill (kernel) | `skills/identity/example-project-identity/SKILL.md` | Identity, behavior, mechanisms, "Project data location" pointer (1 file, ~5 KB) |
| Project | `projects/example-project-identity-distillation/` | profile.md (placeholder), plans/, README.md, OVERVIEW.md (4 files) |

The kernel can be loaded by ANY session that wants the character's
identity rules. The project is consulted only when the user
asks for character appearance / scene description / project
status.

## Decision flowchart

```
User wants to build a character
        │
        ▼
Do they have a reference person / photos?
        │  no → ask for reference (P1 pitfall)
        ▼ yes
Will the project produce multiple files that change over time?
        │  no → one-shot character, put it all in the skill
        ▼ yes
Is this character one of N that share structure / a kernel?
        │  no → still split, but use a single project dir
        ▼ yes
        │
        ▼
   ┌────────────────────────────────────────────┐
   │  skill/identity/<slug>/      →  KERNEL    │
   │  projects/<slug>-*/           →  ARTIFACTS │
   └────────────────────────────────────────────┘
```
