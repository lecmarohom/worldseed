# NPC Relationship Assessment

Write a full assessment of your relationship and history with a specific NPC. Reviews every interaction, maps relationship evolution, and surfaces what this NPC means to the story.

## Usage

```
/rpg-npc-assess <NPC Name>
```

## Workflow

### 1. Gather Evidence

Load in order:
1. NPC note from `world/npcs/<Name>.md`
2. Every session note mentioning this NPC (search vault for their name)
3. Every encounter note featuring this NPC
4. Faction note if they belong to one
5. Any active adventure notes referencing them

### 2. Assess Relationship Depth

For each arc or period, classify your evidence level:
- **Direct**: Significant face-to-face encounters, strong story impact
- **Observed**: Seen them act or heard about them, limited direct interaction
- **Indirect**: Only know of them through other NPCs, lore, or oracle results

Be explicit about this in the assessment. Never overclaim the relationship.

### 3. Draft the Assessment

For each section:

**Interaction History** (per encounter or session):
- Lead with the context ("first met in X location during Y arc")
- Describe what happened and why it mattered — behaviors and decisions, not just events
- Include one specific moment that defined the relationship if possible

**Relationship Arc**:
- Lead with the current status and how it got there
- Each major shift should have evidence — what happened that changed things?
- Reference specific oracle results if they defined the relationship direction

**NPC's Role in the Story**:
- What function do they serve — antagonist, mentor, ally, wildcard, mirror?
- What do they want, and does that align or conflict with the character's goals?
- Are they static or have they evolved?

**Open Threads**:
- What's unresolved between the character and this NPC?
- What did they promise or threaten?
- What questions does the character have about them?

### 4. Quality Checks

- [ ] Every claim backed by vault evidence (session/encounter notes)
- [ ] No invented conversations ("they said X" when X isn't in the notes)
- [ ] Relationship status reflects actual play, not wishful thinking
- [ ] Open threads are specific to THIS NPC, not generic hooks
- [ ] Assessment tone sounds like reflection, not data analysis

### 5. Fact-Check

Enter plan mode and verify every factual claim against vault sources:
- Dates, encounter sequences, relationship shifts
- Direct actions attributed to the NPC
- Claims about "first", "only", or "every" — these are easy to get wrong

### 6. Save

Save to `thinking/<npc-name>-assessment.md` for review.
After finalizing, update `world/npcs/<Name>.md` with key insights and promote relationship arc to the NPC's `## Key Moments` section.

## Tone Rules

- Write like you're analyzing someone you've actually played with across many sessions
- Specific enough to be credible, honest enough to be useful
- No generic "important NPC" language — what makes THIS one distinct to THIS character's story?
- It's okay for some sections to be short if that's all the evidence supports — don't pad
