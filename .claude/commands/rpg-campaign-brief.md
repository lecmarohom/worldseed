# Generate Campaign Brief

Generate a campaign summary document from vault data. Supports arc-level briefs (one story arc) and full campaign briefs (everything so far).

## Usage

```
/rpg-campaign-brief <scope> [arc or period]
```

Examples:
- `/rpg-campaign-brief arc "Arc 1 - The Iron Road"`
- `/rpg-campaign-brief campaign "all"`

## Subagent

- **`campaign-chronicler`** — aggregates all evidence (session notes, encounter outcomes, NPC arcs, character growth, oracle results) for the period

Launch the subagent first to gather raw material, then use its output to write the brief.

## Workflow

### 1. Gather Data

Read these vault sources:
- `character/<arc>/Arc Brief.md` (or current arc brief) — full context
- `character/journal/` — arc journal entries
- `campaign/sessions/` — session notes for the period
- `campaign/encounters/` — encounter outcomes
- `world/npcs/` — NPC arcs for major characters
- `character/abilities/` — ability and growth evidence
- Previous arc briefs for baseline comparison

### 2. Generate Content

**For arc scope:**
- Frame for narrative clarity — story language, not mechanical jargon
- Include: The Arc Narrative (2-3 paragraphs), Key Moments (table), NPC Arcs (major NPCs and how they changed), Character Growth (abilities demonstrated, milestones hit), World Changes (lore revealed, factions shifted), Open Threads (what was left unresolved)
- No wikilinks in the brief — use plain text

**For full campaign scope:**
- Organize by arc with a unifying narrative thread
- Include a character progression table across arcs
- Highlight turning points and defining moments
- Note patterns across the whole campaign

### 3. Create Files

- Markdown version in `character/<arc>/` (for arc briefs) or `campaign/` (for full brief)
- Optional HTML version for sharing or printing

### 4. Verify

- Cross-check key moments against session notes
- Ensure no NPC or faction is misrepresented
- Verify all linked evidence exists in the vault

## Important

- NEVER include mechanical spoilers or GM-facing information in the brief
- Always maintain the player perspective — what the CHARACTER knows and experienced
- When updating, update the brief to reflect the latest session notes
- Brief is narrative-first, not a raw data dump
