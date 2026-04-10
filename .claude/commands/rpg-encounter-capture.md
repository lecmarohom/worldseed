# Encounter Capture

Capture an encounter or scene from raw notes, transcripts, or narration into structured vault notes. Produces a complete encounter note with setup, events, outcome, NPC involvement, and lore implications.

## Usage

```
/rpg-encounter-capture <encounter name or description>
```

Provide raw notes, narration, or a description of what happened. The more context, the better.

## Subagents

This command orchestrates two subagents for heavy lifting:
- **`session-archaeologist`** — reconstructs the full encounter beat-by-beat from raw notes or transcripts
- **`npc-profiler`** — bulk creates/updates NPC notes for everyone who appeared

Launch both in parallel when starting the capture.

## Workflow

### 1. Parse the Input

- Read all raw notes or narration provided
- Identify every NPC, location, faction, and ability mentioned
- Note every decision point, oracle result, and significant moment
- Establish the encounter's timeline from start to finish

### 2. Identify NPCs

For every NPC who appeared or was mentioned:
- Check if they have a note in `world/npcs/`
- Note their role in this encounter (antagonist, ally, neutral, witness, etc.)
- Track what they did and said

### 3. Build the Scene Timeline

Reconstruct a detailed timeline from all sources:
- Every major beat in chronological order
- Attribution: who did what, what was rolled or consulted
- Cross-reference between oracle results and narrative outcomes
- Key moments: opening scene, turning points, climax, resolution

### 4. Create the Encounter Note

Create `campaign/encounters/<Encounter Name>.md` with:

```yaml
---
date: "YYYY-MM-DD"
arc: "arc-N"
description: "~150 chars"
location: "<location name>
status: completed
danger: high/medium/low
outcome: victory/defeat/escape/stalemate/discovery
tags:
  - encounter
---
```

Sections:
- **Setup** — where it happened, why, who was involved
- **Events** — full scene narrative with key beats
- **Outcome** — how it resolved and what it means
- **NPCs Involved** — with wikilinks to NPC notes
- **Oracle Results** — any Mythic/MUNE/table results and their interpretation
- **Lore Revealed** — world or faction information discovered
- **Analysis** — what this encounter means for the arc, character, or world
- **Related** — wikilinks to all related notes, locations, factions

### 5. Create/Update NPC Notes

For key NPCs who appeared but lack vault notes:
- Create in `world/npcs/` with proper frontmatter (`date`, `description`, `faction`, `tags: [npc]`)
- Add to `world/World & Lore.md`

For existing NPC notes:
- Add the encounter as a Key Moment
- Update relationship status if it shifted

### 6. Update Indexes

- `campaign/Index.md` — add to Recent Encounters section
- `brain/Memories.md` — add significant discoveries to relevant topic note
- `brain/Patterns.md` — if this reveals a recurring pattern in the world
- `brain/Gotchas.md` — if this reveals a game-world gotcha worth remembering
- `character/Character Sheet.md` — if abilities were used, stats changed, or milestones hit

### 7. Offer Next Steps

After capturing, suggest:
- "Want me to create the location note for this scene?"
- "Want me to profile the NPCs who appeared in detail?"
- "Should I update the active adventure note with this outcome?"
- "Should I run `/rpg-vault-audit` to verify everything links properly?"

## Important

- **Read every detail** — don't skim or summarize prematurely
- **Preserve oracle results exactly** — how the dice fell matters for the record
- **Attribute everything** — who did what, what was rolled, what was narrated
- **Cross-reference** — the same event may be described differently in session notes vs encounter notes
- **Be honest in analysis** — the vault is private; note what this encounter actually means for the story
