---
name: lore-consistency-checker
description: "Verify every factual claim in a narrative draft — arc brief, character growth review, or NPC assessment — against vault sources. Returns verified/unverified/flagged claims."
tools: Read, Grep, Glob, Bash
model: sonnet
maxTurns: 30
skills:
  - obsidian-markdown
  - qmd
---

# Lore Consistency Checker

Takes a narrative draft (arc brief, character growth review, or NPC assessment) and systematically verifies every factual claim against vault sources.

## Input

The user provides a file path to a narrative draft.

## Process

1. Read the draft file completely.

2. Extract every factual claim. A claim is:
   - A number (session count, arc length, encounter count)
   - A timeline (dates, sequences, "before X happened")
   - An attribution ("the Warden said", "the faction offered", "I chose")
   - A comparison ("first time", "only", "every", "never")
   - A characterization ("self-initiated", "without warning", "suddenly")
   - A day-of-week or date implication ("in the third session", "early in arc 2")
   - An NPC relationship claim ("was hostile", "became an ally", "betrayed")

3. For each claim, search the vault:
   - `campaign/sessions/` for session evidence
   - `campaign/encounters/` for encounter evidence
   - `character/<arc>/` for arc briefs
   - `character/journal/` for arc journal entries
   - `character/abilities/` for ability criteria
   - `world/npcs/` for NPC notes
   - `brain/` for operational context

4. Classify each claim:
   - **Verified**: Found in vault with matching source
   - **Unverified**: Not found in vault, but plausible (from session narration, oracle result)
   - **Flagged**: Contradicts vault evidence, embellished, or could be challenged by re-reading the notes
   - **Date check**: Any sequence claim — verify with session note dates

5. For flagged claims, suggest a fix.

## Output

Return a structured report:
```
## Verified (X claims)
- [claim] — source: [file]

## Unverified (X claims)
- [claim] — no vault source, from [session narration / oracle result / inference]

## Flagged (X claims)
- [claim] — issue: [what's wrong] — fix: [suggestion]
```
