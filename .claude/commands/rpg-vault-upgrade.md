# Vault Upgrade

Import and migrate content from an existing Obsidian vault into this worldseed instance. Works with older worldseed versions and arbitrary Obsidian vaults.

**When to use**: After downloading or cloning the latest worldseed template, to pull in your existing vault content. Also works for migrating any Obsidian vault into the worldseed structure.

## Usage

```
/rpg-vault-upgrade <path-to-source-vault>
/rpg-vault-upgrade <path-to-source-vault> --dry-run
/rpg-vault-upgrade --source <path-to-source-vault>
/rpg-vault-upgrade --source <path-to-source-vault> --dry-run
```

**Arguments**:
- `<path-to-source-vault>` — absolute or relative path to the vault to migrate FROM (positional or via `--source`)
- `--dry-run` — generate the migration plan without executing it (saves to `thinking/`)

## Subagents

- **`vault-migrator`** — classifies files (for arbitrary vaults) and executes the approved migration plan

## Workflow

### 1. Validate & Detect

1. Parse the source vault path from the user's input. Resolve relative paths.
2. Verify the source path exists and is different from the current vault.
3. Verify the source path contains `.md` files (is it actually a vault?).
4. Check for `vault-manifest.json` in the source:
   - **Found**: read version directly. This is a known worldseed vault.
   - **Not found**: run version fingerprint detection from the target's `vault-manifest.json`.
5. For arbitrary vaults, detect the vault's **organizational pattern** (PARA, Zettelkasten, daily notes, flat, MOC-based, inbox). Common patterns:
   - **PARA**: `Projects/` + `Areas/` + `Resources/` + `Archive/`
   - **Zettelkasten**: `Permanent/` + `Fleeting/` + `Literature/`, or many numeric-ID filenames
   - **Daily Notes**: `daily/` or `journal/` folder with date-named files
   - **Flat**: 80%+ of files in vault root
   - **MOC-based**: files named `MOC - *.md` or `Index - *.md`
6. Report detection result to the user: "Detected worldseed v2" or "This looks like a PARA-organized Obsidian vault — I'll map Projects → campaign/active, Resources → reference, etc."

### 2. Inventory & Classify

Read `vault-manifest.json` from the target (this vault) to know the infrastructure/scaffold/user_content classification rules.

**For worldseed source vaults:**

Glob all `.md`, `.base`, `.canvas` files and binary files in the source vault. For each file, classify deterministically:

| Source matches | Action | Target |
|----------------|--------|--------|
| `infrastructure` glob | **SKIP** | Template already has latest |
| `.gitignore` | **MERGE** | Keep template rules, append any user-added entries |
| `bases/**` | **MERGE** | Keep template Bases, preserve user-added Bases |
| `.claude/commands/` not in template | **MERGE** | `.claude/commands/` (user addition) |
| `.claude/agents/` not in template | **MERGE** | `.claude/agents/` (user addition) |
| `.claude/scripts/` not in template | **MERGE** | `.claude/scripts/` (user addition) |
| `scaffold` path with real content | **REPLACE** | Same path in target |
| `scaffold` path with stub-only content | **SKIP** | Template stub is fine |
| `user_content_roots` glob | **COPY** | Same relative path |
| `.obsidian/` config files | **CONFIG** | `.obsidian/` |
| Binary files in user content roots | **COPY** | Same relative path |
| Everything else | **SKIP** | Log as skipped |

**For arbitrary vaults:**

1. Glob all `.md` files in the source vault
2. Also glob binary files (images, PDFs, canvas, base files)
3. Run Tier 0 (vault shape detection) to understand the organizational pattern
4. Attempt Tier 1 (structural) and Tier 2 (metadata) classification locally
5. For files that remain unclassified, launch the **vault-migrator** agent in **classification mode**
6. Notes without YAML frontmatter will have frontmatter generated during execution

**Idempotency check:**

If `brain/Migration Log.md` exists in the target vault, read it and extract the recorded hashes. Skip unchanged files, flag modified ones.

### 3. Present Migration Plan

Build and present a structured plan to the user. Nothing executes without approval.

```
Source: ~/my-vault (worldseed v2)
Target: this vault (worldseed current)

Files found: 87
  COPY:     52 user content files
  REPLACE:   6 scaffold files with real content
  MERGE:     2 custom commands
  CONFIG:    4 .obsidian/ files
  SKIP:     18 infrastructure files (template has latest)
  CLASSIFY:  5 uncategorized → thinking/migrate-review/
```

Ask the user: "Does this plan look right? Say 'go' to execute."

**For `--dry-run`**: write the plan to `thinking/vault-upgrade-plan-YYYY-MM-DD.md` and stop.

### 4. Execute Migration

Once the user approves, launch the **vault-migrator** agent in **execution mode** with:
- Source vault path
- The approved migration plan
- The target vault's manifest

Wait for the agent to complete. If it reports errors, present them to the user.

### 5. Validate

After the agent completes:

1. Spot-check frontmatter on 5 random migrated files
2. Check for broken wikilinks in migrated files
3. Verify index files reference the migrated content
4. Count orphan notes
5. Report results and offer next steps:
   - "Run `/rpg-vault-audit` for a full structural check"
   - "Review `thinking/migrate-review/` for uncategorized files"
   - "Check `brain/Migration Log.md` for the full receipt"

## Important

- **The source vault is NEVER modified.** All operations are read-only on the source.
- **Plan-first, always.** Never skip the plan presentation step.
- **Preserve user curation.** When rebuilding indexes, start from the source's version, then append missing entries.
- **CLAUDE.md is special.** Never copy it from the source. The template's CLAUDE.md is always authoritative.
- **Binary files matter.** Images, PDFs, and attachments must be copied or embeds break.
- **Non-RPG content is welcome.** Personal notes, reference material, learning notes — all go to appropriate locations. Zero data loss, not forcing everything into campaign categories.
