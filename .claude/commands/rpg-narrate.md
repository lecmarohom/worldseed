---
description: "Voice-calibrated editing — makes Claude-drafted text sound like you wrote it, not like AI wrote it."
---

Edit a note to match your writing voice. This is voice calibration, not pattern removal — learn HOW you write, not just what to avoid.

## Usage

```
/rpg-narrate <file path or note name>
```

## Workflow

### 1. Load Voice Samples

Read 2-3 recent notes you actually wrote or heavily edited to calibrate voice:
- `brain/Campaign Goals.md` — how you write about your story
- The most recent `campaign/sessions/*.md` note — natural narrative voice
- Any brain note with your authentic writing style

Extract voice fingerprint: sentence length, punctuation habits, how you open sections, how you describe action and atmosphere, ratio of direct-to-descriptive language, use of dashes and fragments.

### 2. Read Target Note

Read the note specified in $ARGUMENTS (resolve as wikilink name or file path).

Detect context from frontmatter and folder:
- **`campaign/sessions/`** → narrative, personal, uses "I", okay to be informal and visceral
- **`campaign/encounters/`** → precise, atmospheric, event-focused, no filler
- **`character/journal/`** → reflective, first-person, emotionally honest
- **`brain/`** → terse shorthand, fragments okay
- **Default** → like explaining the session to a friend who plays TTRPG

### 3. Edit In-Place

Rewrite the note's content to match your voice. Key principles:

**Voice rules (from samples):**
- Direct statements, not hedged ones ("The ambush was brutal" not "The encounter presented some challenges")
- Match your natural rhythm — fragments, dashes, whatever you actually use
- Descriptions should be sharp, not softened
- A concise 600-char scene is better than a padded 950-char one

**Anti-patterns (kill these):**
- "Notably", "significantly", "demonstrates", "leveraged", "facilitated"
- "It's worth noting that..." — just note it
- "This showcases..." — just describe what happened
- Hedge stacking: "potentially", "arguably", "it could be said that"
- Empty transitions: "Moving forward", "In terms of", "With regard to"
- Passive voice where active is natural: "was encountered" → "met"
- Bullet points that all start with the same word pattern
- Rhetorical questions followed by immediate answers

**Preserve untouched:**
- All YAML frontmatter (pass through unchanged)
- `[[wikilinks]]` and `[[link|aliases]]`
- `![[embeds]]`
- Callout blocks (`> [!type]`)
- Block IDs (`^block-id`)
- Code blocks
- Tables (content can be edited, structure preserved)
- Checkboxes and task items

### 4. Summarize Changes

Present a brief summary (NOT a full diff):
- **Tone shift**: what changed overall (e.g., "removed hedging, sharpened scene descriptions")
- **Key rewrites**: 2-3 examples of before/after for the most significant changes
- **Preserved**: confirm what was left untouched and why

Don't show unchanged sections. The user can run `git diff` for the full picture.

## Important

- This is NOT "remove AI words from a list." It's "make this sound like the same person who wrote the other notes in this vault."
- If the note is already well-written, say so and make minimal changes. Don't edit for the sake of editing.
- Respect the context — an encounter note should stay evocative even after humanizing. A session note can be loose and conversational.

Content to edit:
$ARGUMENTS
