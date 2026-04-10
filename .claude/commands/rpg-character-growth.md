# Character Growth Review

Write a character growth assessment for an arc or period. Reviews ability use, milestone achievements, narrative arc, and character development — all grounded in vault evidence.

## Usage

```
/rpg-character-growth [arc]
```

Default scope: current arc.

## Context: Character Development

Adapt this to your game system. Common patterns:

- **Development axes**: Story Impact (what was achieved), Abilities (skills/moves demonstrated), Relationships (NPCs meaningfully engaged), Character Voice (how the character grew as a person)
- **Solo play note**: Your character's arc is entirely in your hands — the growth review surfaces whether the character is evolving with intention or drifting

## Workflow

### 1. Load Context

Read in order:
1. `brain/Campaign Goals.md` — current story arcs and character goals
2. `character/<arc>/Arc Brief.md` — the full private arc brief if it exists
3. Previous arc review — baselines for comparison
4. Arc journal entries in `character/journal/` covering the period
5. All ability notes in `character/abilities/`
6. Session notes for the period
7. Encounter notes for the period

### 2. Draft Story Impact

For each significant quest or encounter completed (within narrative scope):
- Open with the character's role and what was at stake
- Cover impact dimensions: what was achieved, how it was handled, what complications arose
- Include specific evidence: session dates, NPC names, oracle results
- End with what it meant for the character or world

### 3. Assess Ability Development

For each ability in `character/abilities/`:
- Was it used this arc?
- Are there 2+ sessions linking back to this ability?
- Which abilities are underdeveloped — flagged as growth areas?

Draft a short narrative per active ability:
- **Ability texts are NOT story descriptions** — the story section already covers WHAT. Ability texts cover HOW the character expressed this capability.
- Lead with behaviors and choices, not just outcomes
- Reference the previous arc baseline if applicable

### 4. Assess Relationships

For each significant NPC relationship:
- How did it change this arc?
- Is there evidence in the vault?
- Any unresolved threads that define the relationship going forward?

### 5. Character Voice

Reflect on who the character is becoming:
- Are there consistent choices across this arc?
- Has the character's voice or approach shifted since the last review?
- What does this character believe, fear, want?

### 6. Quality Checks

- [ ] Every factual claim backed by vault evidence
- [ ] No invented moments ("faced X dilemma" when X never came up)
- [ ] Dates verified — check session notes
- [ ] Relationship claims grounded in NPC note history
- [ ] Character voice section reflects actual play, not aspiration

### 7. Fact-Check Pass

Enter plan mode. For every claim:
- Is it in the vault? Which session or encounter note?
- Could a reader challenge it with "when did that happen?"
- If the claim names an NPC, location, or ability — does it exist in the vault?

Flag and fix anything that doesn't pass.

### 8. Save

Save draft to `thinking/character-growth-arc-N.md` for review.
After finalizing, promote to `character/<arc>/Arc Brief.md`.

## Tips

1. **The growth review is for you** — it helps you understand where your character is going, not just where they've been.
2. **Check ability use early.** An unused ability is a story signal — either introduce it or let it go.
3. **Relationships are the heart of solo play.** If no NPC has changed status this arc, that's worth noting.
4. **Fact-check before finalizing.** Plan mode catches invented moments before they become canon.
