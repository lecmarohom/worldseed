---
description: "Run the full bard pipeline — novelist → humanizer → editor → proofreader — for one novel chapter. Produces a final chapter in novel/chapters/."
---

# Bard — Write Chapter

Runs the full four-stage bard pipeline for one chapter of the campaign novel.

## Usage

```
/bard-write [chapter number or title or session reference]
```

Examples:
- `/bard-write 1` — write chapter 1
- `/bard-write "Kessport"` — write the chapter covering the Kessport scene
- `/bard-write session:2026-04-10` — write from a specific session note
- `/bard-write` — **catch-up mode**: write ALL sessions not yet covered by a chapter

## Pipeline

Run agents in sequence. Each agent receives the output of the previous stage.

```
[Vault sources]
      ↓
 bard-novelist     →  novel/drafts/<chapter>-raw.md
      ↓
 bard-humanizer    →  novel/drafts/<chapter>-humanized.md
      ↓
 bard-editor       →  novel/drafts/<chapter>-edited.md
      ↓
 bard-proofreader  →  novel/chapters/<chapter>.md
                      novel/Index.md (updated)
```

## Instructions

1. **Determine scope** from `$ARGUMENTS`:

   **If arguments provided** — target that specific chapter or session.

   **If no arguments (catch-up mode):**
   - Read `novel/Index.md` to collect all chapters already written (by `source_session` frontmatter)
   - Glob `campaign/sessions/*.md` to get all session notes, sorted by date ascending
   - Diff: find every session note that does NOT have a corresponding chapter in `novel/chapters/`
   - Process them in chronological order — one chapter per session note
   - After all chapters are written, report a summary of everything produced

2. **Run bard-novelist** — pass the chapter scope. Wait for the raw draft file path.

3. **Run bard-humanizer** — pass the raw draft path. Wait for the humanized draft file path.

4. **Run bard-editor** — pass the humanized draft path. Wait for the edited draft file path and editor verdict.
   - If verdict is **"Structural issue — recommend revision"**: pause and report to the user before continuing.

5. **Run bard-proofreader** — pass the edited draft path. Wait for verdict.
   - If verdict is **HELD**: stop and report the blocking fact conflict to the user.
   - If verdict is **PASSED** or **PASSED WITH FLAGS**: continue.

6. **Report to user:**
   - Final chapter location: `novel/chapters/<chapter>.md`
   - Word count
   - Sessions used as source
   - Any flags from the proofreader (for vault cleanup)
   - Suggested scope for next chapter

## Individual Stage Commands

To run a single stage manually:
- `/bard-novelist [scope]` — raw draft only
- `/bard-humanize [draft path]` — humanize a specific file
- `/bard-edit [draft path]` — edit a specific file
- `/bard-proof [draft path]` — proofread and fact-check a specific file
