# Oracle Consult

Consult an oracle (Mythic GME, MUNE, CRGE, random tables, etc.) for a yes/no question, scene setup, or random element. Interprets the result in context and logs it to the vault.

## Usage

```
/rpg-oracle-consult <question or type> [oracle system]
```

Examples:
- `/rpg-oracle-consult "Does the guard notice me?" mythic`
- `/rpg-oracle-consult "Scene setup for the tavern meeting"`
- `/rpg-oracle-consult "Random NPC motivation"`

## Workflow

1. **Identify oracle type** — determine what kind of result is needed:
   - **Fate question** (yes/no): "Does the bridge hold?", "Is the merchant hostile?"
   - **Scene setup**: unexpected element, altered scene, interrupt
   - **Random element**: NPC trait, location feature, event complication
   - **Custom table**: if the user specifies a table from `reference/`

2. **Check vault context** — run `qmd query "$ARGUMENTS"` to surface related notes:
   - Current chaos/momentum level (if using Mythic GME — check session note or `character/Character Sheet.md`)
   - Relevant NPCs, factions, or locations involved
   - What has happened before in this context

3. **Consult the oracle** — apply the appropriate system:

   **Mythic GME (fate questions)**:
   - Use the current chaos factor to determine odds
   - Roll (or use random number in range 1-100)
   - Determine: No And / No / No But / Yes But / Yes / Yes And
   - Check for random event (doubles): if triggered, generate a random event with action/subject tables

   **MUNE**:
   - Yes: likely vs unlikely odds
   - But/And modifiers based on logic and narrative flow

   **Freeform / narrative interpretation**:
   - If no specific system, interpret based on current story context and dramatic weight
   - Lean toward "yes, but..." and "no, but..." over flat yes/no to keep story moving

4. **Interpret in context** — don't just report the raw result; explain:
   - What the result means narratively
   - How it changes the current scene
   - What the logical consequence is

5. **Log the result** — append to the current session note in `campaign/sessions/` under `## Oracle Results`:

   ```markdown
   - **[YYYY-MM-DD]** [System] — Q: "[Question]" → **[Result]** — [Narrative interpretation]
   ```

   If no session note exists for today, create a stub first.

6. **Suggest next beat** — based on the result, suggest what happens next in the scene.

## After the Consult

Use `/rpg-dump` or `/rpg-encounter-capture` to flesh out the scene that resulted from the oracle consultation.

## Important

- **Always interpret, never just report** — a raw "Exceptional Yes" is not useful; what it means in THIS scene is
- **Preserve exact results** — the oracle roll/result should be logged verbatim for reference
- **Honor narrative logic** — if the result is absurd in context, flag it and offer alternatives
- **Track chaos factor** — if using Mythic GME, update the chaos level in the session note after each scene
