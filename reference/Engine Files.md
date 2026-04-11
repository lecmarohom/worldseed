---
date: 2026-04-10
description: "Index of all game engine infrastructure files in this vault — templates, commands, agents, skills, config, and operational brain notes. Excludes all player and campaign content."
tags:
  - reference
  - index
aliases:
  - Engine Files
---

# Engine Files

All infrastructure files that ship with the worldseed vault. These are not player or campaign content — they define how the vault works, not what happened in it.

---

## Root

| File | Purpose |
|------|---------|
| `CLAUDE.md` | Primary instruction file — vault structure, workflows, rules |
| `AGENTS.md` | Agent instruction file (Gemini/other AI agents) |
| `GEMINI.md` | Gemini-specific instructions |
| `README.md` | Public-facing vault description |
| `CHANGELOG.md` | Version history for template releases |
| `CONTRIBUTING.md` | Contribution guidelines |
| `SESSIONFLOW.md` | Session workflow documentation |
| `Home.md` | Vault entry point with embedded dashboards |
| `vault-manifest.json` | Template metadata, frontmatter schemas, version fingerprints |

---

## Configuration

| File | Purpose |
|------|---------|
| `.claude/settings.json` | Claude Code hooks — SessionStart, UserPromptSubmit, PostToolUse, PreCompact, Stop |
| `.claude/memory-template.md` | Memory file scaffold |
| `.claude-plugin/plugin.json` | Plugin definition |
| `.claude-plugin/marketplace.json` | Plugin marketplace metadata |
| `.codex/hooks.json` | Codex hook configuration |
| `.gemini/settings.json` | Gemini settings |
| `.obsidian/app.json` | Obsidian app config |
| `.obsidian/appearance.json` | Obsidian appearance settings |
| `.obsidian/core-plugins.json` | Obsidian core plugins |
| `.obsidian/workspace.json` | Obsidian workspace layout |

---

## Brain — Operational (Infrastructure)

These brain notes are Claude's operational knowledge about the vault, not campaign state.

| File | Purpose |
|------|---------|
| `brain/Memories.md` | Index of memory topics — pointers to topic notes |
| `brain/Skills.md` | Vault-specific workflows and slash command documentation |
| `brain/Patterns.md` | Recurring patterns Claude has learned about this vault |
| `brain/Gotchas.md` | Known pitfalls and edge cases |
| `brain/Key Decisions.md` | Significant vault or workflow decisions |
| `brain/North Star.md` | Living goals document — current focus and aspirations |

---

## Templates

| File | Purpose |
|------|---------|
| `templates/Decision Record.md` | Template for campaign decisions |
| `templates/Thinking Note.md` | Scratchpad / reasoning template |
| `templates/Work Note.md` | Work note template |
| `templates/Review Template.md` | Review / retrospective template |
| `templates/Competency Note.md` | Competency tracking template |

---

## Slash Commands (`.claude/commands/`)

| Command | Purpose |
|---------|---------|
| `rpg-world-create.md` | First-time world setup |
| `rpg-session-start.md` | Session kickoff |
| `rpg-session-end.md` | Full session review and wrap-up |
| `rpg-dump.md` | Freeform capture — routes to right notes |
| `rpg-narrate.md` | Voice-calibrated editing |
| `rpg-arc-review.md` | Arc synthesis across sessions |
| `rpg-session-log.md` | Capture raw session transcript |
| `rpg-encounter-capture.md` | Capture encounter or scene |
| `rpg-oracle-consult.md` | Log oracle result |
| `rpg-npc-profile.md` | Deep NPC profile |
| `rpg-campaign-brief.md` | Generate campaign summary |
| `rpg-character-growth.md` | Character growth review |
| `rpg-npc-assess.md` | NPC relationship assessment |
| `rpg-vault-audit.md` | Audit indexes, links, orphans |
| `rpg-vault-upgrade.md` | Import content from another vault |
| `rpg-prep-scene.md` | Prep for an upcoming scene |
| `rpg-prep-session.md` | Prep for a session by topic |
| `rpg-intake.md` | Process session notes inbox |
| `rpg-adventure-archive.md` | Archive a completed adventure |

---

## Bard System — Novel Pipeline

| File | Purpose |
|------|---------|
| `.claude/agents/bard-novelist.md` | Stage 1 — writes raw chapter from vault sources |
| `.claude/agents/bard-humanizer.md` | Stage 2 — removes AI prose patterns, adds human rhythm |
| `.claude/agents/bard-editor.md` | Stage 3 — structural edit: pacing, POV, scene shape |
| `.claude/agents/bard-proofreader.md` | Stage 4 — grammar + vault fact validation, writes final |
| `.claude/commands/bard-write.md` | Orchestration command — runs full pipeline |
| `novel/Index.md` | Table of contents for generated novel chapters |

---

## Agents (`.claude/agents/`)

| Agent | Purpose |
|-------|---------|
| `story-weaver.md` | Finds uncaptured story beats and growth moments |
| `lore-loader.md` | Loads all vault context about an NPC/location/concept |
| `cross-linker.md` | Finds missing wikilinks and orphans |
| `npc-profiler.md` | Bulk create/update NPC notes from transcripts |
| `campaign-chronicler.md` | Aggregates story evidence for an arc |
| `session-archaeologist.md` | Full session reconstruction from raw notes |
| `vault-librarian.md` | Deep vault maintenance |
| `lore-consistency-checker.md` | Verifies lore claims against vault sources |
| `vault-migrator.md` | Classifies and migrates content from another vault |

---

## Skills (`.claude/skills/`)

| Skill | Purpose |
|-------|---------|
| `obsidian-markdown/SKILL.md` | Obsidian-flavored markdown syntax reference |
| `obsidian-markdown/references/CALLOUTS.md` | Callout types reference |
| `obsidian-markdown/references/EMBEDS.md` | Embed syntax reference |
| `obsidian-markdown/references/PROPERTIES.md` | Frontmatter properties reference |
| `obsidian-cli/SKILL.md` | Obsidian CLI commands reference |
| `obsidian-bases/SKILL.md` | Bases (.base files) reference |
| `obsidian-bases/references/FUNCTIONS_REFERENCE.md` | Bases formula functions |
| `json-canvas/SKILL.md` | JSON Canvas (.canvas files) reference |
| `json-canvas/references/EXAMPLES.md` | Canvas examples |
| `qmd/SKILL.md` | QMD semantic search reference |
| `defuddle/SKILL.md` | Defuddle web content extraction reference |

---

## GitHub

| File | Purpose |
|------|---------|
| `.github/pull_request_template.md` | PR template for vault contributions |

---

## Related

- [[CLAUDE.md]]
- [[Home]]
