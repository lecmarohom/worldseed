🌐 **English** | [日本語](README.ja.md) | [中文](README.zh-CN.md) | [한국어](README.ko.md)

<p align="center">
  <img src="worldseed-logo.png" alt="Worldseed" width="120">
</p>

<h1 align="center">Worldseed</h1>

[![Claude Code](https://img.shields.io/badge/claude%20code-full%20support-D97706)](https://docs.anthropic.com/en/docs/claude-code)
[![Codex CLI](https://img.shields.io/badge/codex%20cli-hooks%20%2B%20commands-10A37F)](https://github.com/openai/codex)
[![Gemini CLI](https://img.shields.io/badge/gemini%20cli-hooks%20%2B%20commands-4285F4)](https://github.com/google-gemini/gemini-cli)
[![Obsidian](https://img.shields.io/badge/obsidian-1.12%2B-7C3AED)](https://obsidian.md)
[![Obsidian CLI](https://img.shields.io/badge/obsidian--cli-integrated-E6E6E6)](https://github.com/kepano/obsidian-cli)
[![Obsidian Skills](https://img.shields.io/badge/obsidian--skills-integrated-8B5CF6)](https://github.com/kepano/obsidian-skills)
[![QMD](https://img.shields.io/badge/qmd-semantic%20search-FF6B6B)](https://github.com/tobi/qmd)
[![Python](https://img.shields.io/badge/python-3.8%2B-3776AB)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

> **An Obsidian vault that gives AI agents persistent memory for solo tabletop RPG play.** Built for Claude Code, with working hooks for Codex CLI and Gemini CLI. Start a session, describe the scene, and the agent handles the rest — session notes, NPC profiles, world-building, character tracking. Every session builds on the last.

---

## 🔴 The Problem

Solo TTRPG is powerful, but your notes forget. Every session starts from zero — no context on your active quests, your NPCs, your story patterns, your oracle results. You re-explain the same lore. You lose decisions made three sessions ago. The world never feels alive.

## 🟢 The Solution

Give your game a living world brain.

```
You: "start session"
Agent: *reads Campaign Goals, checks active adventures, scans recent session notes*
Agent: "You're pursuing the Iron Road quest, following the Pale Warden's trail.
        Last session you discovered the Brotherhood's hidden cache — the oracle
        pointed east. Three open threads from Session 7 are still unresolved."
```

Works with **Claude Code** (full support), **Codex CLI**, and **Gemini CLI** — same hooks, same commands, same vault.

---

## ⚡ See It In Action

<p align="center">
  <img src="worldseed-demo.gif" alt="Worldseed demo — session start and dump commands" width="800">
</p>

**Session kickoff:**

```bash
/rpg-session-start
# → loads Campaign Goals, active adventures, open threads, recent session notes
# → "You have 1 active quest. The Pale Warden's trail goes cold at the fortress.
#    Session 7 left 3 open threads. The oracle said 'yes, but' — still unresolved."
```

**Brain dump after a session:**

```bash
/rpg-dump Played for two hours. Infiltrated the Brotherhood fortress through
the sewer entrance. The Pale Warden wasn't there but left a letter — she knows
about me. Found a prisoner named Kael who claims to be a Brotherhood defector.
Decided to trust him for now. Oracle said "Yes, And" when I asked if he was
telling the truth. Escaped through the northern gate.
```

```
→ Updated campaign/active/Iron Road.md with fortress infiltration outcome
→ Created campaign/encounters/Brotherhood Fortress Infiltration.md
→ Created world/npcs/Kael the Defector.md with initial context
→ Updated world/npcs/The Pale Warden.md with Key Moment: left a warning letter
→ Logged oracle result in campaign/sessions/Session 2026-04-10.md
→ Added open thread: "What does Kael actually want?"
```

**Encounter capture:**

```bash
/rpg-encounter-capture The ambush at the crossroads
# → session-archaeologist reconstructs beat-by-beat from raw notes
# → npc-profiler creates notes for new NPCs involved
# → Full timeline, oracle results, lore revealed
```

**End of session:**

```
You: "wrap up"
# → verifies all notes have links
# → updates indexes
# → story-weaver finds uncaptured story beats
# → suggests improvements
```

---

## 🚀 Quick Start

1. Clone this repo (or use it as a **GitHub template**)
2. Open the folder as an **Obsidian vault**
3. Enable the **Obsidian CLI** in Settings → General (requires Obsidian 1.12+)
4. Run your agent in the vault directory: **`claude`**, **`codex`**, or **`gemini`**
5. Fill in **`brain/Campaign Goals.md`** with your story arcs — this grounds every session
6. Start playing

### 🔍 Optional: QMD Semantic Search

For semantic search across the vault (find "what happened with the Warden" even if the note is titled "Iron Road Fortress Encounter"):

```bash
npm install -g @tobilu/qmd
qmd collection add . --name vault --mask "**/*.md"
qmd context add qmd://vault "Solo TTRPG vault: campaign notes, NPCs, locations, factions, session logs, oracle results"
qmd update && qmd embed
```

> [!NOTE]
> If QMD isn't installed, everything still works — the agent falls back to the Obsidian CLI and grep.

---

## 📋 Requirements

- [Obsidian](https://obsidian.md) 1.12+ (for CLI support)
- An AI coding agent: [Claude Code](https://docs.anthropic.com/en/docs/claude-code) (full support), [Codex CLI](https://github.com/openai/codex), or [Gemini CLI](https://github.com/google-gemini/gemini-cli)
- [Python 3.8+](https://python.org/downloads) (for hook scripts)
- Git (for version history)
- [QMD](https://github.com/tobi/qmd) (optional, for semantic search)

---

## ⚙️ How It Works

**Folders group by purpose. Links group by meaning.** A note lives in one folder (its home) but links to many notes (its context). Your agent maintains this graph — linking session notes to NPCs, locations, factions, and abilities automatically. When you want to recap an arc, the backlinks on each NPC note are already the story trail. A note without links is a bug.

**Vault-first memory** keeps context across sessions and machines. All durable knowledge lives in `brain/` topic notes (git-tracked, Obsidian-browsable, linked). Claude Code's `MEMORY.md` (`~/.claude/`) is an auto-loaded index that points to vault locations — never the storage itself. This means the world survives machine changes and is part of the graph.

**Sessions have a designed lifecycle.** The `SessionStart` hook auto-injects your Campaign Goals, active adventures, recent session notes, open threads, and the full vault file listing — your agent starts every session with story context, not a blank slate. At the end, say "wrap up" and the agent runs `/rpg-session-end` — verifying notes, updating indexes, and spotting uncaptured story beats. The `CLAUDE.md` operating manual governs everything in between: where to file things, how to link, when to split a note, what to do with encounters and oracle results.

### 🔗 Hooks

Five lifecycle hooks handle routing automatically:

| Hook | When | What |
|------|------|------|
| 🚀 SessionStart | On startup/resume | QMD re-index, inject Campaign Goals, active adventures, recent changes, open threads, file listing |
| 💬 UserPromptSubmit | Every message | Classifies content (encounter, lore discovery, milestone, NPC moment, oracle result, world-building, quest update) and injects routing hints |
| ✍️ PostToolUse | After writing `.md` | Validates frontmatter, checks for wikilinks |
| 💾 PreCompact | Before context compaction | Backs up session transcript to `thinking/session-logs/` |
| 🏁 Stop | End of session | Checklist: archive completed adventures, update indexes, check orphans |

> [!TIP]
> You just narrate. The hooks handle the routing.

### ⚡ Token Efficiency

Worldseed does **not** dump your entire vault into context. It uses tiered loading to keep token costs low:

| Tier | What | When | Cost |
|------|------|------|------|
| **Always** | `CLAUDE.md` + SessionStart context (Campaign Goals excerpt, git summary, open threads, vault file listing) | Session start | ~2K tokens |
| **On-demand** | QMD semantic search results | When the agent needs specific context | Targeted |
| **Triggered** | Classification routing hints | Every message | ~100 tokens |
| **Triggered** | PostToolUse validation | After `.md` writes | ~200 tokens |
| **Rare** | Full file reads | Only when explicitly needed | Variable |

SessionStart loads **lightweight context** — small excerpts from key files, filenames, and git summary — not full note contents. The agent queries by meaning via QMD before reading files, so it pulls only what's relevant.

### 🌐 Using with Other Agents

Worldseed works with Claude Code, Codex CLI, and Gemini CLI. The vault conventions in `CLAUDE.md`, the hook scripts in `.claude/scripts/`, and the 18 commands in `.claude/commands/` are all agent-agnostic — pure Markdown, Python, and shell with no SDK dependencies.

**Claude Code** — full support. Hooks, commands, subagents, and the memory system all work out of the box.

**Codex CLI** — reads `AGENTS.md` natively. Hook config at `.codex/hooks.json` wires the same hook scripts Claude Code uses. Commands work as regular prompts (e.g. type `rpg-session-start` without the `/` prefix).

**Gemini CLI** — reads `GEMINI.md` natively. Hook config at `.gemini/settings.json` maps Gemini's event names to the shared hook scripts.

**Other agents** (Cursor, Windsurf, GitHub Copilot, JetBrains AI) — read `AGENTS.md` for vault conventions. Hook support varies by agent.

> [!NOTE]
> Hooks, commands, subagent prompts, and vault memory (`brain/`) are all agent-agnostic. Only the `~/.claude/` auto-memory loader is Claude Code-specific.

---

## 📅 Session Workflow

**Session start**: Run `/rpg-session-start`. Your agent loads your Campaign Goals, active adventures, open threads, and recent session notes. You get a structured summary and suggested scene priorities.

**During play**: Narrate naturally. Mention an NPC you encountered, an oracle result you got, a decision the character made, a discovery that changes the world. The classification hook nudges the agent to file each piece correctly. For bigger brain dumps, use `/rpg-dump` and narrate everything at once.

**End of session**: Say "wrap up" and the agent invokes `/rpg-session-end` — verifies notes, updates indexes, checks links, spots uncaptured story beats.

**Between arcs**: Run `/rpg-arc-review` for cross-session synthesis — Campaign Goals alignment, patterns, uncaptured beats, and next-session priorities. Run `/rpg-vault-audit` to catch orphan notes, broken links, and stale content.

**Arc wrap-up**: Run `/rpg-character-growth` and get a structured arc brief with all the story evidence already linked.

---

## 🛠️ Commands

Defined in `.claude/commands/`. Run them in Claude Code, Codex CLI, or Gemini CLI.

| Command | What It Does |
|---------|-------------|
| `/rpg-session-start` | Session kickoff — loads context, reviews last session, surfaces open threads, suggests priorities |
| `/rpg-dump` | Freeform capture — narrate anything, routes it all to the right notes |
| `/rpg-session-end` | Full session review — verify notes, indexes, links, suggest improvements |
| `/rpg-narrate` | Voice-calibrated editing — makes AI-drafted text sound like you wrote it |
| `/rpg-arc-review` | Arc synthesis — cross-session patterns, Campaign Goals alignment, uncaptured story beats |
| `/rpg-session-log` | Capture a session transcript into a structured vault note |
| `/rpg-encounter-capture` | Capture an encounter or scene into structured notes |
| `/rpg-oracle-consult` | Consult an oracle (Mythic GME, MUNE, etc.) and log the result |
| `/rpg-npc-profile` | Deep scan an NPC — full history, relationships, motivations |
| `/rpg-campaign-brief` | Generate a campaign summary brief for an arc or full campaign |
| `/rpg-character-growth` | Write a character growth review — abilities, milestones, arc reflections |
| `/rpg-npc-assess` | Assess your relationship and history with a specific NPC |
| `/rpg-vault-audit` | Audit indexes, links, orphans, stale context |
| `/rpg-vault-upgrade` | Import content from an existing vault — version detection, classification, migration |
| `/rpg-prep-scene` | Prep for an upcoming scene — load NPC context, open threads, considerations |
| `/rpg-prep-session` | Prep for a session by topic — subject-forward briefing with open threads and complications |
| `/rpg-intake` | Process session notes inbox — classify and route to the right vault notes |
| `/rpg-adventure-archive` | Move a completed adventure from active/ to archive/, update indexes |

---

## 🤖 Subagents

Specialized agents that run in isolated context windows. They handle heavy operations without polluting your main conversation.

| Agent | Purpose | Invoked by |
|-------|---------|------------|
| `story-weaver` | Finds uncaptured story beats and character growth moments | `/rpg-session-end`, `/rpg-arc-review` |
| `lore-loader` | Loads all vault context about an NPC, location, faction, or concept | Direct |
| `cross-linker` | Finds missing wikilinks, orphans, broken backlinks | `/rpg-vault-audit` |
| `npc-profiler` | Bulk creates/updates NPC notes from session transcripts | `/rpg-encounter-capture` |
| `campaign-chronicler` | Aggregates all story evidence for an arc or campaign period | `/rpg-campaign-brief` |
| `session-archaeologist` | Full session reconstruction — every beat, decision, oracle result | `/rpg-encounter-capture` |
| `vault-librarian` | Deep vault maintenance — orphans, broken links, stale notes | `/rpg-vault-audit` |
| `lore-consistency-checker` | Verify every lore claim in a narrative draft against vault sources | `/rpg-character-growth`, `/rpg-npc-assess` |
| `vault-migrator` | Classify, transform, and migrate content from a source vault | `/rpg-vault-upgrade` |

> [!NOTE]
> Subagents are defined in `.claude/agents/`. You can add your own for domain-specific workflows.

---

## 🌍 World Graph

The vault doubles as a living world model:

1. **NPC notes** in `world/npcs/` define every character — one note per NPC with role, faction, relationship, and key moments
2. **Session notes** link to NPCs, locations, and abilities in their `## Related` section, building an evidence graph automatically
3. **Backlinks accumulate automatically** — arc prep becomes reading the backlinks panel on each NPC note
4. **Arc journal** aggregates story beats per arc with links to evidence notes
5. **`/rpg-npc-profile`** deep-scans an NPC across all session and encounter notes and writes a structured profile
6. **`/rpg-campaign-brief`** generates a full arc brief by aggregating everything: session notes, encounter outcomes, NPC arcs, and oracle results

> [!TIP]
> To get started: create NPC notes from the template, then link your session notes to them as you go. The graph does the rest.

---

## 📊 Bases

The `bases/` folder contains database views that query your notes' frontmatter properties. They update automatically as notes change.

| Base | Shows |
|------|-------|
| Campaign Dashboard | Active adventures filtered by arc, grouped by status |
| Encounters | All encounters sorted by danger level and date |
| NPC Directory | Everyone in `world/npcs/` with role, faction |
| Session History | All session notes sortable by arc and date |
| Character Milestones | Milestone achievements with arc and evidence |
| Ability Map | Abilities with usage counts from backlinks |
| Templates | Quick access to all templates |

`Home.md` embeds these views, making it the vault's dashboard.

---

## 📁 Vault Structure

```
Home.md                 Vault entry point — embedded Base views, quick links
CLAUDE.md               Operating manual — read by your agent every session
AGENTS.md               Multi-agent guide — Codex, Cursor, Windsurf, etc.
GEMINI.md               Multi-agent guide — Gemini CLI
vault-manifest.json     Template metadata — version, structure, schemas
CHANGELOG.md            Version history
CONTRIBUTING.md         Template development checklist
README.md               Product documentation
LICENSE                 MIT license

bases/                  Dynamic database views (Campaign Dashboard, Encounters, NPCs, etc.)

campaign/
  active/               Current adventures (1–3 files at a time)
  archive/YYYY/         Completed adventures, organized by year
  encounters/           Encounter and scene docs
  sessions/             Session notes — named Session YYYY-MM-DD.md
  inbox/                Raw session notes to process — drop and run /rpg-intake
  Index.md              Map of Content for all campaign notes

world/
  npcs/                 One note per NPC — role, faction, relationship, key moments
  factions/             One note per faction — members, goals, interactions
  locations/            One note per location — description, factions, events
  World & Lore.md       MOC for world knowledge

character/
  Character Sheet.md    Living character document — stats, abilities, arc milestones
  journal/              Arc journal entries (one per arc)
  abilities/            One note per ability, move, or spell
  achievements/         Milestone and achievement notes
  <arc>/                Arc briefs and reflection docs

brain/
  Campaign Goals.md     Story arcs and focus areas — read every session
  Memories.md           Index of memory topics
  Key Decisions.md      Significant decisions and their reasoning
  Patterns.md           Recurring patterns observed across play
  Gotchas.md            Things to watch out for in this world
  Skills.md             Custom workflows and slash commands

reference/              Game system rules, oracle tables, SRDs
thinking/               Scratchpad for drafts — promote findings, then delete
templates/              Obsidian templates with YAML frontmatter

.claude/
  commands/             18 slash commands
  agents/               9 subagents
  scripts/              Hook scripts + charcount.sh utility
  skills/               Obsidian + QMD skills
  settings.json         5 hooks configuration
```

---

## 📝 Templates

Templates with YAML frontmatter, each including a `description` field for progressive disclosure:

- **Session Note** — date, arc, description, status, tags
- **Encounter Note** — date, arc, location, danger, outcome, description, tags
- **Adventure Note** — date, arc, description, status, tags
- **NPC Note** — date, faction, description, tags
- **Location Note** — date, description, tags
- **Ability Note** — date, description, tags
- **Thinking Note** — date, description, context, tags (scratchpad — delete after promoting)

---

## 🔧 What's Included

### 🧩 Obsidian Skills

[kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) pre-installed in `.claude/skills/`:

- **obsidian-markdown** — Obsidian-flavored markdown (wikilinks, embeds, callouts, properties)
- **obsidian-cli** — CLI commands for vault operations
- **obsidian-bases** — Database-style `.base` files
- **json-canvas** — Visual `.canvas` file creation
- **defuddle** — Web page to markdown extraction

### 🔍 QMD Skill

A custom skill in `.claude/skills/qmd/` that teaches the agent to use [QMD](https://github.com/tobi/qmd) semantic search proactively — before reading files, before creating notes (to check for duplicates), and after creating notes (to find related content that should link to it).

---

## 🎨 Customize It

This is a starting point. Adapt it to how you play:

| What | Where |
|------|-------|
| Your story arcs | `brain/Campaign Goals.md` — grounds every session |
| Your world | `world/` — add NPCs, factions, locations as they appear |
| Your character | `character/` — abilities, journal, milestones |
| Your game system | `reference/` — SRD, oracle tables, random tables |
| Your conventions | `CLAUDE.md` — the operating manual, evolve it as you go |
| Your oracle system | `.claude/commands/rpg-oracle-consult.md` — adapt to Mythic GME, MUNE, CRGE, etc. |

> [!IMPORTANT]
> `CLAUDE.md` is the operating manual. When you change conventions, update it — your agent reads it every session.

---

## 🔄 Upgrading

### Ask your agent

The easiest way — just tell your agent:

```
Update this vault to the latest worldseed from <your repo url>
```

The agent will pull the latest changes, resolve conflicts, and update infrastructure files.

### Updating an existing clone

If you cloned the repo directly:

```bash
cd your-vault
git pull origin main
```

### Migrating from an older vault

Using an older version or any Obsidian vault? The `/rpg-vault-upgrade` command migrates your content into the latest template:

```bash
# 1. Clone the latest worldseed
git clone <your repo url> ~/new-vault

# 2. Open it in your agent
cd ~/new-vault && claude   # or codex, or gemini

# 3. Run the upgrade pointing to your old vault
/rpg-vault-upgrade ~/my-old-vault
```

The agent will:
1. **Detect** your vault version or identify it as a non-worldseed vault
2. **Inventory** every file — classify as user content, scaffold, infrastructure, or uncategorized
3. **Present a migration plan** — you see exactly what will be copied, transformed, and skipped
4. **Execute** after your approval — transforms frontmatter, fixes wikilinks, rebuilds indexes
5. **Validate** — checks for orphans, broken links, missing frontmatter

Your old vault is **never modified**. Use `--dry-run` to preview the plan without executing.

> [!NOTE]
> Works with any Obsidian vault. For non-worldseed vaults, the agent reads each note and classifies it semantically — routing campaign notes, NPCs, encounters, and lore to the right folders.

---

## 🙏 Design Influences

- [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) — Official Obsidian agent skills
- [James Bedford](https://x.com/jameesy) — Vault structure philosophy, separation of AI-generated content
- [arscontexta](https://github.com/agenticnotetaking/arscontexta) — Progressive disclosure via description fields, session hooks

---

## 📄 License

MIT
