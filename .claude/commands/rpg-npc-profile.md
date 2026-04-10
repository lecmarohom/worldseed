# NPC Deep Profile

Deep dive on a specific NPC — reconstruct their full history from vault sources, map every interaction, and produce a rich profile.

## Usage

```
/rpg-npc-profile <NPC name>
```

Example: `/rpg-npc-profile "The Pale Warden"`

## Workflow

1. **Search the vault** — run `qmd query "$ARGUMENTS"` and `qmd vsearch "$ARGUMENTS"` to find everything related to this NPC

2. **Load their primary note** — read `world/npcs/$ARGUMENTS.md` if it exists; note what's already captured

3. **Scan all session notes** — search `campaign/sessions/` for every mention of this NPC:
   - What happened in each encounter
   - What was said or implied
   - How the relationship shifted over time

4. **Scan all encounter notes** — search `campaign/encounters/` for encounters featuring this NPC:
   - Their role in each encounter (antagonist, ally, neutral, etc.)
   - What abilities or tactics they used
   - What was revealed about their motivations

5. **Produce structured analysis** with these sections:
   - **First Appearance**: when and where they first showed up, initial impression
   - **Interaction Timeline**: table of every significant encounter with date, context, and relationship status
   - **Motivations**: what drives them based on all evidence
   - **Faction Connections**: which factions they're tied to and how
   - **Relationship Status**: current standing with the player character
   - **Key Quotes / Actions**: notable verbatim moments from session notes
   - **Unresolved Threads**: open questions, things they promised, threats made
   - **Full Encounter Table**: every appearance with session reference

6. **Update vault** — save to `world/npcs/<Name>.md` with frontmatter:

   ```yaml
   ---
   date: "<today>"
   description: "<one-line summary of this NPC's role in the story>"
   faction: "<primary faction>"
   tags:
     - npc
   ---
   ```

## Important

- Be thorough — this feeds into prep for future encounters with this NPC
- Note when they behaved unexpectedly (these are character-defining moments)
- Identify patterns in how they respond to the player character
- Flag any contradictions between earlier and later portrayals
