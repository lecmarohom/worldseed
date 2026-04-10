---
description: "Arc synthesis — cross-session review of vault activity, Campaign Goals alignment, patterns, uncaptured story beats, and forward priorities."
---

Cross-session synthesis of the past arc or week. Bridges daily session start (lightweight) and campaign brief (comprehensive). This is ANALYSIS, not verification — find patterns, surface drift, detect uncaptured story moments.

## Subagent

- **`story-weaver`** — run with arc/weekly scope to find uncaptured story beats and character growth moments

## Workflow

### 1. Gather Arc Activity

Automated — no user input needed:

- `git log --since="7 days ago" --oneline --no-merges` — all vault changes
- List all notes modified in the past 7 days (git + filesystem)
- Read any `campaign/sessions/*.md` notes from this period
- Check `campaign/active/` for status changes
- Check `campaign/encounters/` for new or updated encounters
- Read today's daily note if it exists: `obsidian daily:read`

### 2. Campaign Goals Alignment

Read `brain/Campaign Goals.md` and compare actual activity against stated arcs:

- **Aligned sessions**: which current story arcs got attention this period?
- **Drift**: sessions that don't map to any stated goal (not necessarily bad — flag it)
- **Silent arcs**: focus areas with zero session notes, zero note updates, zero mentions
- **Emerging themes**: story patterns suggesting a focus shift that hasn't been written down yet

### 3. Cross-Session Patterns

Look across the period's notes for:
- Recurring themes (same NPC, location, or faction appearing across multiple sessions)
- Multiple encounters touching the same faction or region
- Topics appearing in BOTH session notes and character journal (these are signals)
- Story context that evolved across sessions (decisions that shifted, understanding that deepened)

### 4. Uncaptured Story Beat Detection

Run the `story-weaver` subagent with its standard scope, then filter its findings down to beats that clearly occurred in the past period.

Additionally check:
- Were completed quests logged in `character/Character Sheet.md` or the current arc journal?
- Any NPC moments or relationship shifts not captured?
- Encounter outcomes not bragged about in the character journal?

### 5. Ability & Growth Signal Mapping

For each ability in `character/abilities/`:
- Was it used this period? (check session note links, encounter roles)
- If yes, is the ability explicitly linked from the evidence note?

Present as a compact table: ability name, used (yes/no), linked (yes/no).

### 6. Forward Look

- Open threads or upcoming plot hooks from active adventure notes
- Campaign Goals that need attention next session
- NPCs or factions worth investigating further
- Suggested priority ordering for next session based on goals + momentum + gaps

### 7. Present Synthesis

Structure the output as:

- **This Period**: 3-5 bullet summary of what actually happened
- **Campaign Goals Check**: alignment status — what's on track, what drifted, what's silent
- **Patterns**: cross-session themes worth noting
- **Uncaptured Story Beats**: anything that should be in the arc journal (from story-weaver)
- **Ability Coverage**: compact table
- **Next Session**: suggested priorities and attention areas

After presenting, offer:
- "Want me to add any of these to the arc journal?"
- "Should I update Campaign Goals with any story direction shifts?"
- "Want me to save this as `thinking/arc-review-YYYY-MM-DD.md`?"

## Important

- This is transient analysis by default — do NOT create a file unless the user asks.
- Keep the tone analytical, not cheerful. This is a story check, not a celebration.
- Be honest about drift and silent arcs — the value is in surfacing what's NOT happening, not just what is.
- Don't duplicate session start (daily, what's next) or session end (session, verify quality). This is SYNTHESIS across sessions.
- If it was a light period (few commits, no new notes), say so. Don't pad the analysis.
