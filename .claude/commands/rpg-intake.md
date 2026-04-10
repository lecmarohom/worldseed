---
description: "Process all unread session notes in campaign/inbox/ — reads each file, classifies content, routes to the right vault notes, then clears the inbox."
---

# Session Notes Intake

Scans `campaign/inbox/` for unprocessed session exports and routes everything to the correct vault locations automatically. No arguments needed — just drop files and run.

## Usage

```
/rpg-intake
```

Drop any exported or raw session note into `campaign/inbox/` first. Run this command after. Naming convention: `YYYY-MM-DD <Topic or Scene>.md`.

## Workflow

### 1. Scan the Inbox

List all `.md` files in `campaign/inbox/` excluding `README.md`. If the folder is empty, say so and stop.

For each file found, read the full content before doing anything else.

### 2. Identify Content Type

For each note, determine what kind of content it contains:

- **Session log** — narrative account of a full game session
- **Encounter note** — a specific scene or combat with its own arc
- **Lore dump** — world-building, faction details, or location descriptions
- **Oracle log** — a record of oracle consultations and their results
- **NPC detail** — character notes about a specific NPC
- **Decision** — a significant story or character choice that needs its own record
- **Mixed** — multiple types in one note (process each piece separately)

Use the note's content, title, and any tags to make this call.

### 3. Search for Related Vault Context

Before routing, run `qmd query "<session topic or NPC name>"` to find existing notes the content should attach to. Prefer appending to existing notes over creating new ones for small updates.

### 4. Route Content

Apply these routing rules to each piece of content:

| Content Type | Destination |
|---|---|
| Full session log | Create `campaign/sessions/Session YYYY-MM-DD.md` using session note structure |
| Specific encounter or scene | Create `campaign/encounters/<Scene Name>.md` |
| Active quest or adventure update | Append to relevant `campaign/active/<Adventure>.md` |
| New adventure or quest not in vault | Create `campaign/active/<Adventure>.md` |
| Significant decision | Create Decision Record in `campaign/` + add to Decisions Log in `campaign/Index.md` |
| Action item or open thread | Append as `- [ ]` to the relevant session or adventure note |
| Story milestone or achievement | Add to `character/Character Sheet.md` with link to source note |
| New NPC mentioned not in vault | Create stub in `world/npcs/<Name>.md` |
| New location mentioned not in vault | Create stub in `world/locations/<Name>.md` |
| Lore discovery | Append to relevant faction, location, or NPC note |
| Oracle result | Append to relevant session note under `## Oracle Results` |
| Blocker or unresolved thread | Append to relevant adventure note under `## Open Threads` |

For session notes, use this structure:

```markdown
---
date: YYYY-MM-DD
arc: arc-N
description: "Session YYYY-MM-DD — <one-line summary>"
tags:
  - session-note
status: completed
---

# Session YYYY-MM-DD

## Key Moments

## Decisions Made

## Oracle Results

## Open Threads

- [ ] 

## Related

- [[<Location>]]
- [[<NPC>]]
```

### 5. Cross-Link

After routing all content:

- Every new note must link to at least one existing note
- Every existing note updated must have its Related section checked — add any new links that are now relevant
- If an NPC appeared, link to their `world/npcs/` note from the session note and vice versa
- If a location was visited, link to their `world/locations/` note

### 6. Clear the Inbox

After processing each file, confirm what was routed and ask:

> "Done processing `<filename>`. Delete from inbox?"

If yes, delete the file. If no, leave it and move on.

After all files are processed, present a summary:

### Summary Format

```
## Intake Complete

Processed: <N> file(s)

### Routed
- <filename> → <list of notes created or updated>
- ...

### New Notes Created
- <path>
- ...

### Open Threads Captured
- [ ] <thread> → <note>
- ...

### Decisions Logged
- <decision> → <note>
- ...

### Milestones Added to Character Sheet
- <milestone>
- ...

### Items That Needed a Judgment Call
(anything you weren't sure how to classify — ask the user)
```

## Important

- **Never delete a file without confirmation** — always ask first
- If a note is ambiguous (can't tell what session it belongs to, or what arc it's from), ask before routing
- Prefer appending to existing notes over creating new ones for small updates
- If the file has no date in its name, use today's date
- This command handles structured exports — for freeform brainstorming or ad hoc capture, use `/rpg-dump`
