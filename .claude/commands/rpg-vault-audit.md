# Vault Audit

Deep structural audit of the vault. Checks indexes, folder placement, frontmatter, links, Bases, and consistency. Fix what can be fixed, flag what needs user input.

**When to use**: After substantial sessions, after reorganization, or periodically to maintain vault health. For lighter end-of-session checks, use `/rpg-session-end` instead.

## Usage

```
/rpg-vault-audit
```

## Subagents

This command orchestrates two subagents for deep analysis:
- **`vault-librarian`** — orphan detection, broken links, frontmatter validation, stale notes, index consistency
- **`cross-linker`** — finds missing wikilinks, orphan notes, broken backlinks

Launch `vault-librarian` first for the structural audit, then `cross-linker` for link quality.

## Workflow

### 1. Check Folder Structure

Verify the vault matches the expected layout:
- `Home.md` exists at vault root
- `bases/` contains all `.base` files (none scattered elsewhere)
- `campaign/active/` contains only notes with `status: active`
- `campaign/archive/2025/` and `campaign/archive/2026/` contain only `status: completed` notes
- `campaign/encounters/` contains only notes tagged `encounter`
- `campaign/sessions/` contains only session notes
- `world/npcs/` contains only notes tagged `npc`
- `world/factions/` contains only notes tagged `faction`
- `world/locations/` contains only notes tagged `location`
- `templates/` contains only template files (with `{{placeholders}}`)
- `thinking/` is clean (no leftover drafts that should have been promoted)
- Nothing unexpected at vault root (allowed: `Home.md`, `CLAUDE.md`, `vault-manifest.json`, `CHANGELOG.md`, `CONTRIBUTING.md`, `README.md`, `LICENSE`, `.gitignore` — no user notes)

### 2. Check Indexes

Read and verify each index file:
- `Home.md` — do embedded Base views reference existing Bases? Are quick links valid?
- `campaign/Index.md` — are active adventures still active? Are completed items in the right section? Any missing notes?
- `brain/Memories.md` — is the "Recent Context" section current? Any stale claims?
- `world/World & Lore.md` — are NPC, faction, and location links current?
- `character/Character Sheet.md` — does it reflect the most recent session?
- `brain/Skills.md` — are all slash commands registered? Workflows still valid?

### 3. Check Frontmatter Completeness

For each note type, verify required properties:

**Session notes** (`campaign/sessions/`):
- Required: `date`, `arc`, `description`, `status`, `tags: [session-note]`

**Encounter notes** (`campaign/encounters/`):
- Required: `date`, `arc`, `description`, `tags: [encounter]`
- Required: `location`, `danger`, `outcome`, `status`

**NPC notes** (`world/npcs/`):
- Required: `date`, `description`, `tags: [npc]`
- Optional but recommended: `faction`

**Faction notes** (`world/factions/`):
- Required: `date`, `description`, `tags: [faction]`

**Location notes** (`world/locations/`):
- Required: `date`, `description`, `tags: [location]`

**Brain notes** (`brain/`):
- Required: `description`, `tags: [brain]`

**Ability notes** (`character/abilities/`):
- Required: `date`, `description`, `tags: [ability]`

### 4. Check for Duplicate Tags

Scan all notes for duplicate entries in the `tags` array. Fix any found.

### 5. Check Status/Folder Alignment

- Notes in `campaign/active/` must have `status: active`
- Notes in `campaign/archive/` must have `status: completed`
- No `status: active` notes in archive, no `status: completed` notes in active

### 6. Check Bases

For each `.base` file in `bases/`:
- Do filters still match the expected notes?
- Are templates excluded?
- Do referenced properties exist in the target notes?
- Do formula references exist?

### 7. Check for Orphans

- Are there notes in `campaign/active/` or `campaign/archive/` not linked from `campaign/Index.md`?
- Are there encounter notes not linked from at least one session note?
- Are there NPC notes not linked from `world/World & Lore.md`?
- Are there notes without any inbound links at all?
- Are there thinking notes that should have been promoted or deleted?

### 8. Check Links

- Scan for wikilinks that reference notes that don't exist (broken links)
- Check that bidirectional links exist where expected (session note ↔ NPC, session note ↔ encounter)
- Verify `## Related` sections aren't empty on session and encounter notes

### 9. Check for Stale Context

- Read `brain/Memories.md` "Recent Context" — is anything outdated?
- Read `world/World & Lore.md` — any NPC roles, faction standings, or locations that changed?
- Check `brain/Key Decisions.md`, `brain/Patterns.md`, `brain/Gotchas.md` for outdated claims
- Check `brain/Campaign Goals.md` — does Current Focus reflect the actual story direction?

### 10. Check for Mixed Context

Per vault rules, each note should cover ONE concept. Flag notes that:
- Mix session narrative with lore reference
- Mix NPC profiles with encounter outcomes
- Have 3+ independent sections that don't need each other

### 11. Check Claude Config

- `.claude/settings.json` — are hooks well-formed and referencing correct paths?
- `.claude/commands/` — do all commands reference correct folder structure?
- `CLAUDE.md` — any stale instructions that contradict current vault state?

### 12. Fix and Report

- Fix what's clearly wrong (broken links, missing frontmatter, duplicate tags, wrong folder)
- For ambiguous issues, list them and ask the user
- Summarize:
  - **Fixed**: issues resolved
  - **Flagged**: needs user input
  - **Suggested**: improvements for the vault

## Important

- Don't delete anything without asking
- Don't create new notes during audit — just fix existing ones
- Preserve existing frontmatter when editing
- If a note is in the wrong folder, move it with `git mv`
- Update `brain/Memories.md` index if memory topics changed
- Use parallel agents for large audits
