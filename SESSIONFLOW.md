---
date: 2026-04-10
description: "How Worldseed works — session lifecycle, vault structure, commands, agents, and the graph model"
tags:
  - index
---

# Session Flow

How Worldseed works — the session lifecycle, vault structure, commands, agents, and the graph model. See also [[CLAUDE]] for full rules and [[Home]] for the vault entry point.

---

## The Core Idea

Your agent starts every session already knowing your world. A `SessionStart` hook automatically loads your Campaign Goals, active adventures, recent session notes, and open threads before you type anything. You narrate, the agent files it.

---

## Session Lifecycle

### Starting

**First time?** Run `/rpg-world-create`. It walks you through 8 prompts — world, tone, the wound, your character, the hook, texture, inspirations, system — and seeds the vault with `Campaign Goals`, a starting adventure, `World & Lore`, and your `Character Sheet`. Takes 5–15 minutes. At the end it offers a first scene.

**Returning?** Run `/rpg-session-start`. You get:

- What happened last session
- Active quests and their status
- Open threads still unresolved
- Suggested scene to prioritize

`/rpg-session-start` also detects an empty vault and routes to `/rpg-world-create` automatically.

### During Play

Just talk. A `UserPromptSubmit` hook classifies every message (encounter, NPC moment, oracle result, lore discovery, etc.) and tells the agent where to file it.

For bigger dumps, `/rpg-dump` takes a freeform narration and routes everything automatically.

### Ending

Say "wrap up" and `/rpg-session-end` runs automatically. It verifies notes have wikilinks, updates indexes, and calls the `story-weaver` agent to find any uncaptured story beats.

---

## Vault Structure

```
campaign/          ← what's happening
  active/          ← current quests (1-3 files)
  sessions/        ← one note per game session
  encounters/      ← individual scenes and fights
  inbox/           ← drop raw notes, run /rpg-intake

world/             ← who and where
  npcs/            ← one note per NPC
  factions/        ← one note per faction
  locations/       ← one note per location

character/         ← your character
  Character Sheet.md
  abilities/       ← one note per ability or move
  journal/         ← arc narrative journals
  achievements/    ← milestones

brain/             ← Claude's memory
  Campaign Goals.md   ← read every session
  Memories.md
  Patterns.md
  Gotchas.md
  Key Decisions.md
```

---

## Commands

### Session Commands

| Command | What It Does |
|---------|-------------|
| `/rpg-session-start` | Kickoff briefing — loads context, surfaces open threads, suggests scene |
| `/rpg-dump` | Route a freeform narration dump to the right notes |
| `/rpg-oracle-consult` | Consult Mythic GME / MUNE and log the result |
| `/rpg-encounter-capture` | Capture a scene or fight in full |
| `/rpg-session-log` | Capture a full session transcript into a structured note |
| `/rpg-session-end` | Full session review — verify notes, update indexes, run story-weaver |

### Prep Commands

| Command | What It Does |
|---------|-------------|
| `/rpg-prep-scene` | Brief on an NPC before a scene — context, open threads, oracle suggestions |
| `/rpg-prep-session` | Brief on a topic or location — open threads, complications, likely decisions |

### Review Commands

| Command | What It Does |
|---------|-------------|
| `/rpg-arc-review` | Cross-session synthesis — arc alignment, patterns, uncaptured beats |
| `/rpg-campaign-brief` | Full arc or campaign summary document |
| `/rpg-character-growth` | Arc growth review with vault evidence |
| `/rpg-npc-assess` | Full relationship history with a specific NPC |

### World Commands

| Command | What It Does |
|---------|-------------|
| `/rpg-npc-profile` | Deep dive on an NPC — history, motivations, all appearances |
| `/rpg-narrate` | Rewrite AI-drafted text in your voice |

### Maintenance Commands

| Command | What It Does |
|---------|-------------|
| `/rpg-intake` | Process dropped notes from campaign/inbox/ |
| `/rpg-vault-audit` | Find orphans, broken links, stale notes |
| `/rpg-adventure-archive` | Move a completed quest to archive/ |
| `/rpg-vault-upgrade` | Import an existing vault |

---

## Agents

Heavy operations run in isolated context windows so they don't bloat your conversation.

| Agent | When It Runs |
|-------|-------------|
| `story-weaver` | End of session — finds uncaptured story beats |
| `lore-loader` | On demand — full context brief on any NPC, location, or concept |
| `session-archaeologist` | Reconstructs a session from raw or fragmented notes |
| `npc-profiler` | Bulk creates or updates NPC notes from a session |
| `campaign-chronicler` | Aggregates all evidence for an arc brief |
| `lore-consistency-checker` | Verifies claims in a narrative draft against vault sources |
| `cross-linker` | Finds missing wikilinks and orphan notes |
| `vault-librarian` | Full structural health check |
| `vault-migrator` | Classifies and migrates content from another vault |

---

## The Graph

The vault is a knowledge graph, not just a folder of notes. Every session note links to the NPCs, locations, and abilities that appeared. Every NPC note accumulates backlinks from sessions. When you want arc prep, open an NPC note and read the backlinks panel — the story trail is already there.

**A note without links is a bug.** The hooks and agents enforce this automatically.

Note types have roles in the graph:

- **Evidence nodes** (sessions, encounters) — link outward to NPCs, locations, abilities
- **Concept nodes** (abilities, factions, locations) — stay definitional, receive backlinks
- **Index nodes** (campaign/Index.md, World & Lore, Character Sheet) — curate links, navigational
- **NPC nodes** (world/npcs/) — link to factions and locations, receive backlinks from sessions

---

## Hooks

Five hooks run automatically in the background:

| Hook | Trigger | What Happens |
|------|---------|-------------|
| `SessionStart` | On startup or resume | Loads Campaign Goals, active adventures, recent notes, open threads, vault file listing |
| `UserPromptSubmit` | Every message | Classifies content type and injects routing hints |
| `PostToolUse` | After writing any `.md` file | Validates frontmatter, checks for wikilinks |
| `PreCompact` | Before context compaction | Backs up session transcript to `thinking/session-logs/` |
| `Stop` | End of session | Lightweight checklist — archive, update indexes, check orphans |

---

## What's Partially Wired

The `/rpg-oracle-consult` command references Mythic GME and MUNE but uses generic logic. Once the rulebook is available in text form, the following can be hardcoded:

- Fate Chart odds by Chaos Factor and likelihood
- Chaos Factor tracking in session notes and `character/Character Sheet.md`
- Random Event triggers (doubles on the Fate Chart)
- Mythic-specific frontmatter properties: `chaos_factor`, `threads`, `npcs`
- Thread List and NPC List management as vault indexes
- `story-weaver` agent wired to check for unresolved Mythic threads
