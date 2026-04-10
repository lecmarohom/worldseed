---
description: "Freeform capture mode. Dump anything — session notes, NPC details, lore discoveries, oracle results, decisions — and I'll route it all to the right notes with proper templates, frontmatter, and wikilinks."
---

Process the following freeform dump. For each distinct piece of information:

1. **Classify** it: encounter/scene, NPC detail, lore discovery, oracle result, milestone, world-building, quest update, decision, or general session note.
2. **Search first**: Use `qmd vsearch` (or `obsidian search` if QMD unavailable) to check if a related note already exists. Prefer appending to existing notes over creating new ones for small updates.
3. **Create or update** the appropriate note following CLAUDE.md conventions:
   - Correct folder placement (campaign/active/, campaign/encounters/, campaign/sessions/, world/npcs/, etc.)
   - Full YAML frontmatter with date, description, tags, and type-specific fields
   - All relevant [[wikilinks]] to NPCs, factions, locations, abilities
4. **Update indexes** as needed (campaign/Index.md, character/Character Sheet.md, world/World & Lore.md)
5. **Cross-link**: Ensure every new note links to at least one existing note and is linked FROM at least one existing note.

After processing everything, provide a summary:
- What was captured and where each piece was filed
- Any new notes created (with paths)
- Any existing notes updated
- Any items you weren't sure how to classify (ask the user)

Content to process:
$ARGUMENTS
