# Capture Session Log

Take a session transcript, raw notes, or summary and create a structured vault note with key moments, decisions, oracle results, open threads, and NPC context.

## Usage

```
/rpg-session-log <date or session name>
```

User will paste the transcript/notes. Example: `/rpg-session-log 2026-04-10`

## Workflow

1. **Parse the input** — handle raw session notes, dictated summaries, or structured transcripts.

2. **Create session note** at `campaign/sessions/Session <YYYY-MM-DD>.md` with:

   ```yaml
   ---
   date: "<session date>"
   arc: "<current arc, e.g. arc-1>"
   description: "<one-line summary of what happened this session>"
   tags:
     - session-note
   status: completed
   ---
   ```

3. **Structure the note** with these sections:
   - **Key Moments** — bullet points of the most important story beats, grouped by scene
   - **Decisions Made** — anything the character chose, including oracle interpretations
   - **Oracle Results** — Mythic/MUNE/random table results and how they were interpreted
   - **NPCs Encountered** — who appeared, what they did, relationship shifts
   - **Discoveries** — lore revealed, locations found, faction intel gained
   - **Open Threads** — unresolved plot hooks, pending questions, things to follow up
   - **Related** — wikilinks to relevant notes

4. **Update related notes**:
   - NPC notes for anyone who appeared (add a Key Moment or update relationship)
   - `campaign/Index.md` (add session to Recent Sessions)
   - `brain/Memories.md` if any world or story context changed significantly
   - `character/Character Sheet.md` if character stats or abilities changed

5. **Check for stale context** — if the session reveals something that contradicts existing vault notes, flag and update.

## Important

- Preserve the narrative tone — don't over-formalize session descriptions
- Flag significant NPC moments — note if they feel like turning points in a relationship
- Separate what HAPPENED from what it MEANS (interpretation goes in "Open Threads")
- Cross-reference with previous session notes for continuity
