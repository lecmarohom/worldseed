---
description: "Prep for a game session by topic — subject-forward briefing with open threads, likely complications, and angles worth exploring."
---

# Session Prep

Deep briefing on a subject before a session. Leads with the topic or location, not just the NPCs. Surfaces what's unresolved and brainstorms complications, risks, and angles that may not have been raised yet.

## Usage

```
/rpg-prep-session <topic>
```

Examples:
- `/rpg-prep-session "Iron Brotherhood Fortress"`
- `/rpg-prep-session "Confronting the Pale Warden"`
- `/rpg-prep-session "Arc 2 opening scene"`
- `/rpg-prep-session "The Thornwood exploration"`

## Workflow

1. **Search the vault** — run `qmd query "$ARGUMENTS"` and `qmd vsearch "$ARGUMENTS"` to find everything related to the topic, including semantically related content

2. **Load all related notes** — read every relevant result: session notes, encounter notes, NPC notes, faction notes, location notes. A session about one topic often touches adjacent arcs and prior decisions

3. **Build the subject picture** — synthesize what the vault knows:
   - Current status and recent developments
   - How this topic connects to other active adventures
   - Prior encounters that affect this situation
   - Outstanding threads directly tied to this subject

4. **Surface open threads** — collect all unresolved threads related to the topic:
   - Open checkboxes (`- [ ]`) from related notes
   - Documented open threads
   - Questions raised but not answered
   - Oracle results that pointed this direction but haven't been followed up

5. **Brainstorm complications** — go beyond what's in the vault; think through:
   - What could go wrong that hasn't been written down yet
   - Dependencies on other factions, NPCs, or locations not yet flagged
   - Decisions that will likely need to be made — and what the options are
   - Edge cases or twists worth considering
   - Things that have come up in similar situations before (check `brain/Gotchas.md`)
   - NPCs not in the scene but whose interests this session affects

6. **Note relevant NPCs** — list who's involved and their role relative to this topic only (not full relationship history — that's `/rpg-prep-scene`)

7. **Oracle suggestions** — list 3-5 good fate questions to have ready for this session based on the open threads

8. **Present the briefing**:

   ### Current State
   Concise synthesis of where things stand on this topic right now.

   ### Open Threads
   All unresolved plots, pending questions, and oracle follow-ups — checklist format.

   ### Likely Decision Points
   What will probably need to be decided or resolved in this session, with options if known.

   ### Complications Worth Considering
   Brainstormed angles, risks, twists, and NPC motivations — especially things NOT already in the vault. This is the most valuable section.

   ### NPCs Involved
   Who's relevant to this topic and in what capacity (role only, not full relationship history).

   ### Oracle Questions to Prep
   Suggested fate questions based on gaps, risks, or unresolved threads.

## After the Session

Use `/rpg-dump` or `/rpg-session-log` to capture outcomes, decisions, and new lore — it will route everything to the right notes.

## Important

- **Lead with the subject, not just the NPCs** — this is a topic briefing
- The Complications section is the core value — push beyond what's already documented
- If the topic has no vault notes, say so and offer to create a stub before the session
- Keep it scannable — the user needs to absorb this quickly before playing
- This is NOT for single-NPC prep — use `/rpg-prep-scene` for NPC-focused prep with relationship context
