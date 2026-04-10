---
description: "Prep for an upcoming scene — load NPC context, surface open threads, suggest approach based on vault state."
---

# Prep for Scene

Prepare for an upcoming scene by gathering everything relevant about the key NPC or situation and current story context.

## Usage

```
/rpg-prep-scene <NPC name or scene topic>
```

Example: `/rpg-prep-scene "The Pale Warden"`

## Workflow

1. **Load NPC or topic context** — read `world/npcs/$ARGUMENTS.md` for role, faction, relationship, and key moments

2. **Load interaction history** — check `campaign/sessions/` and `campaign/encounters/` for prior interactions with this NPC or topic; surface:
   - Unresolved threats or promises from last encounter
   - Topics that recurred across sessions
   - Anything flagged in "Open Threads"

3. **Load active adventures** — read `campaign/Index.md` and relevant `campaign/active/*.md` notes; identify:
   - Adventures this NPC is connected to (via wikilinks or shared faction)
   - Open questions that need a decision or confrontation
   - Story threads that are building toward something

4. **Check Campaign Goals alignment** — read `brain/Campaign Goals.md`; flag:
   - Arcs that are drifting or with no active progress
   - Emerging focus that hasn't been written down yet

5. **Surface open threads to address** — check the NPC's note and recent session notes for:
   - Promises made to or by this NPC
   - Threats issued that haven't resolved
   - Information the character is missing about them

6. **Check open tasks** — run `obsidian tasks daily todo`; flag any stalled or overdue items

7. **Present the prep brief**:

   - **Who / What** — one-line reminder: role, faction, current relationship status
   - **Since Last Time** — unresolved threads, open "Open Threads" signals
   - **What to Push** — plot hooks to advance, questions worth asking this scene
   - **Considerations** — possible complications, NPC motivations that may surface
   - **Oracle Suggestions** — good fate questions to have ready for this scene
   - **Suggested Opening** — a rough scene setup based on vault context

## Important

- This is prep, not a script — surface the relevant context, let the story emerge
- If no prior encounters exist for this NPC, lean harder on faction context and Campaign Goals for material
- Keep the output scannable — this is for reading right before playing, not an essay
- Flag any lore contradictions if the scene might surface them

## After the Scene

Run `/rpg-session-log` or `/rpg-encounter-capture` to file the session notes and update the NPC note.
