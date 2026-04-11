# Worldseed

Personal Obsidian vault — an external brain for solo tabletop RPG play: session notes, world-building, character tracking, and Claude context.

## Skills & Capabilities

This vault has [obsidian-skills](https://github.com/kepano/obsidian-skills) installed in `.claude/skills/`. Follow these skill conventions:

- **obsidian-markdown**: Obsidian-flavored markdown — wikilinks, embeds, callouts, properties. See `references/` for callout types, embed syntax, and property specs. Always prefer `[[wikilinks]]` over markdown links.
- **obsidian-cli**: CLI commands for vault operations when Obsidian is running. See CLI section below.
- **json-canvas**: Create `.canvas` files with nodes, edges, and visual layouts. See `references/EXAMPLES.md`.
- **obsidian-bases**: Create `.base` files with views, filters, and formulas. Bases core plugin is enabled. See `references/FUNCTIONS_REFERENCE.md`.
- **defuddle**: Extract clean markdown from web pages via `defuddle parse <url> --md`.
- **qmd**: Semantic search across the vault via [QMD](https://github.com/tobi/qmd). Use PROACTIVELY before reading files — `qmd query "..."` for hybrid search, `qmd search "..."` for keyword, `qmd vsearch "..."` for semantic. Falls back to grep/glob if QMD not installed.

### Custom Slash Commands

Defined in `.claude/commands/`. See [[Skills]] for full documentation.

| Command | Purpose |
|---------|---------|
| `/rpg-world-create` | **First-time setup** — world creation prompts, seeds Campaign Goals, starting adventure, World & Lore |
| `/rpg-session-start` | Session kickoff — load context, review last session, surface quests and priorities (routes to `/rpg-world-create` if no campaign exists) |
| `/rpg-dump` | Freeform capture — dump anything, gets routed to the right notes |
| `/rpg-session-end` | Full session review — verify notes, indexes, links, suggest improvements |
| `/rpg-narrate` | Voice-calibrated editing — make notes sound like you, not AI |
| `/rpg-arc-review` | Arc synthesis — cross-session patterns, Campaign Goals alignment, uncaptured story beats |
| `/rpg-session-log` | Capture a raw session transcript into a structured vault note |
| `/rpg-encounter-capture` | Capture an encounter or scene into structured vault notes |
| `/rpg-oracle-consult` | Consult an oracle (Mythic GME, MUNE, etc.) and log the result |
| `/rpg-npc-profile` | Deep profile of an NPC — history, relationships, motivations |
| `/rpg-campaign-brief` | Generate a campaign summary brief for an arc or full campaign |
| `/rpg-character-growth` | Write a character growth review — abilities, milestones, arc reflections |
| `/rpg-npc-assess` | Assess your relationship and history with a specific NPC |
| `/rpg-vault-audit` | Audit indexes, links, orphans, stale context |
| `/rpg-vault-upgrade` | Import content from an existing vault into this worldseed instance |
| `/rpg-prep-scene` | Prep for an upcoming scene — load NPC context, open threads, considerations |
| `/rpg-prep-session` | Prep for a game session by topic — subject-forward briefing with open threads |
| `/rpg-intake` | Process session notes inbox — classify and route to the right vault notes |
| `/rpg-adventure-archive` | Move completed adventure from active/ to archive/, update indexes |

## Vault Structure

| Folder | Purpose | Key Files |
|--------|---------|-----------|
| `Home.md` | **Vault entry point** — embedded Base views, quick links | Open this first |
| `vault-manifest.json` | **Template metadata** — version, infrastructure vs user content boundaries, frontmatter schemas, version fingerprints | Used by `/rpg-vault-upgrade` for migration |
| `CHANGELOG.md` | **Version history** — tracks template releases with what changed | Reference for upgrade paths |
| `bases/` | **All Bases centralized** — dynamic views for navigation | `Campaign Dashboard`, `Encounters`, `NPC Directory`, `Session History`, `Character Milestones`, `Ability Map`, `Templates` |
| `campaign/` | Campaign notes index | `Index.md` (detailed MOC) |
| `campaign/active/` | **Current adventures only** (1-3 files) | Move here when starting, move to archive when done |
| `campaign/archive/YYYY/` | Completed adventures organized by year | Grows over time |
| `campaign/encounters/` | Encounter and scene docs | Per-encounter grouping |
| `campaign/sessions/` | Session notes (accumulate per session) | Named `Session YYYY-MM-DD.md` |
| `campaign/inbox/` | **Session notes inbox** — staging area for raw exports, processed by `/rpg-intake` | Drop files, run `/rpg-intake` |
| `character/` | Character sheet, progression, journal | `Character Sheet.md` (index) |
| `character/journal/` | Narrative arc journal entries | One per arc, e.g. `Arc 1 - The Iron Road.md` |
| `character/abilities/` | Atomic ability, move, and skill notes | One note per ability |
| `character/achievements/` | Milestone and achievement notes | Named `<Milestone>.md` |
| `character/<arc>/` | Arc briefs and reflection docs | Per-arc review briefs |
| `brain/` | Claude's operational knowledge | `Memories.md`, `Key Decisions.md`, `Patterns.md`, `Gotchas.md`, `Skills.md`, `Campaign Goals.md` |
| `world/` | World knowledge index | `World & Lore.md` (MOC) |
| `world/npcs/` | Atomic NPC notes | One note per NPC |
| `world/factions/` | Faction notes as graph nodes | One note per faction |
| `world/locations/` | Location notes | One note per location |
| `reference/` | Game system rules, oracle tables, SRDs | System reference documents |
| `thinking/` | Scratchpad for drafts and reasoning | Named `YYYY-MM-DD-topic.md` |
| `templates/` | Obsidian templates | `Session Note.md`, `Encounter Note.md`, etc. |
| `.claude/commands/` | 18 slash commands | See command table above |
| `.claude/agents/` | 9 subagents | See subagents table below |
| `.claude/scripts/` | Hook scripts | `session-start.sh`, `classify-message.py`, `validate-write.py`, `pre-compact.sh` |
| `.claude/skills/` | Obsidian + QMD skills | Loaded automatically via Skill tool |

## Obsidian CLI

When Obsidian is running, prefer CLI over raw filesystem. It provides vault-aware search, backlink discovery, and property management. Fall back to filesystem when Obsidian is not running.

```bash
obsidian read file="Note Name"                    # Read a note
obsidian create name="Name" content="..." silent   # Create without opening
obsidian append file="Name" content="..."          # Append to note
obsidian search query="text" limit=10              # Vault-aware search
obsidian backlinks file="Name"                     # Discover connections
obsidian tags sort=count counts                    # List all tags
obsidian tasks daily todo                          # Open tasks
obsidian daily:read                                # Today's daily note
obsidian property:set name="status" value="done" file="Name"
obsidian orphans                                   # Unlinked notes
```

`file=` resolves like a wikilink (by name). `path=` for exact path from root. Use `silent` to prevent files from opening. Run `obsidian help` for full reference.

## Session Workflow

### Starting a Substantial Session

The `SessionStart` hook automatically injects rich context: vault file listing, Campaign Goals, active adventures, recent git changes, open quests, and triggers a QMD re-index. Most context is already loaded — you don't need to manually read files.

**Shortcut**: Run `/rpg-session-start` for a structured session kickoff that reads everything and presents a summary with suggested scene priorities.

If doing it manually:

1. Read `Home.md` — vault entry point with embedded dashboards
2. Read `brain/Campaign Goals.md` — ground suggestions in current story arcs
3. Check `campaign/Index.md` — see active adventures and recent session notes
4. Scan `brain/Memories.md` — index of memory topics, then read relevant topic notes
5. `obsidian tasks daily todo` — see pending items

### Ending a Substantial Session

Run `/rpg-session-end` to do a full review of the session. It must be invoked explicitly — do not trigger it automatically from phrases like "wrap up" or similar.

If `/rpg-session-end` is not invoked, at minimum do these before wrapping up:

1. **Archive completed adventures**: `git mv` from `campaign/active/` to `campaign/archive/YYYY/`, update `status: completed` (or use `/rpg-adventure-archive`)
2. Update `campaign/Index.md` if new notes or decisions were created
3. Update the relevant brain topic note (`brain/Key Decisions.md`, `brain/Patterns.md`, `brain/Gotchas.md`) with key learnings
4. Update `world/World & Lore.md` if world knowledge changed
5. Update `character/Character Sheet.md` if character state changed
6. Offer to update `brain/Campaign Goals.md` if story direction shifted or new arc emerged
7. Verify all new notes link to at least one existing note (orphans are bugs)
8. If events demonstrated an ability or growth moment, add ability links to the session note's `## Related`
9. Run `/rpg-vault-audit` if the session created many notes

Skip steps that don't apply. The goal is transferring durable knowledge from conversation to vault state.

### Thinking Workflow

Use `thinking/` for drafts, reasoning, and analysis before writing final notes. **Thinking notes are scratchpads, not storage.** They exist to help you reason — once the reasoning produces durable knowledge, promote it to proper notes and delete the scratchpad.

1. Create a thinking note: `thinking/YYYY-MM-DD-descriptive-name.md`
2. Use the Thinking Note template
3. Reason through the problem, analyze options, draft content
4. Promote findings to atomic notes in the correct folder (not one monolith — one note per distinct concept)
5. Delete the thinking note — it served its purpose
6. If the thinking process itself is worth preserving (unusual), keep it but link to the promoted notes

### Creating Notes

1. **Always use YAML frontmatter** with at minimum `date`, `description` (~150 chars), `tags`, and type-specific fields. Session notes and encounters also need `arc` (e.g., `arc-1`). Encounters need `location`, `danger`, `outcome`.
2. **Use templates** from `templates/`. Fill `{{placeholders}}` with real values.
3. **Place files correctly**:
   - **Active** adventures, quest notes, decisions — `campaign/active/`
   - **Completed** adventure notes — `campaign/archive/YYYY/` (by year)
   - Encounter/scene docs — `campaign/encounters/`
   - Session notes — `campaign/sessions/`
   - Character growth content — `character/` (arc subfolder for arc briefs)
   - Milestone achievements — `character/achievements/`
   - Ability definitions — `character/abilities/`
   - NPCs — `world/npcs/`
   - Factions — `world/factions/`
   - Locations — `world/locations/`
   - Claude operational context — `brain/`
   - Game system rules and oracle tables — `reference/`
   - Drafts — `thinking/`
   - Vault root: `Home.md`, `CLAUDE.md`, `AGENTS.md`, `vault-manifest.json`, `CHANGELOG.md`. No user notes at root.
4. **Name files descriptively.** Use the note title as filename.

### Note Types

| Type | Location | Naming | Key Sections |
|------|----------|--------|--------------|
| Adventure note | `campaign/active/` (then `archive/YYYY/` when done) | Descriptive title | Context, What/Why, Open Threads, Related |
| Encounter/Scene | `campaign/encounters/` | Descriptive scene title | Setup, Events, Outcome, NPCs Involved, Lore, Related |
| Session note | `campaign/sessions/` | `Session YYYY-MM-DD.md` | Key Moments, Decisions Made, Oracle Results, Open Threads, Related |
| NPC note | `world/npcs/` | NPC name | Role & Faction, Relationship, Key Moments, Notes |
| Location note | `world/locations/` | Location name | Description, Factions Present, Events, Notes |
| Faction note | `world/factions/` | Faction name | Members, Goals, Interactions |
| Ability note | `character/abilities/` | Ability/move/spell name | Definition, Triggers, Usage log |
| Arc journal | `character/journal/` | Arc name | Arc summary, growth, themes |
| Arc brief | `character/<arc>/` | `<Arc> Brief.md` | Narrative arc, key moments, abilities demonstrated |
| Brain note | `brain/` | Topic name | Topic-specific content |

### Linking — This Is Critical

**Graph-first, not folder-first.** Folders help browse in the sidebar. Links help discover through connections. Both matter, but links are the primary organizational tool.

**A note without links is a bug.** When creating a note, the FIRST thing to do after writing content is add wikilinks. Every new note must link to at least one existing note.

**Atomicity rule**: Before writing or appending to any note, ask: "Does this cover multiple distinct concepts that could be separate nodes?" If a note has or would have 3+ independent sections that don't need each other to make sense, split into atomic notes that link to each other.

Note types have graph roles:
- **Evidence nodes** (session notes, encounter docs): add outbound links to NPCs, locations, and abilities demonstrated
- **Concept nodes** (abilities, factions, locations): stay definitional — evidence arrives via backlinks
- **Index nodes** (Index, Character Sheet, Memories, World & Lore): actively curate links — they're navigational
- **NPC nodes** (world/npcs/): link to factions, locations, encounters. Receive backlinks from session notes.

Link syntax:
- `[[Note Title]]` — standard wikilink
- `[[Note Title|display text]]` — aliased link
- `[[Note Title#Heading]]` — deep link to section
- `![[Note Title]]` — embed content inline
- `[[Note Title#^block-id]]` — link to specific block

#### When to Link

- **Session note <-> Encounter**: bidirectional links
- **Session note -> Ability**: in `## Related`, link to abilities used this session
- **Session note -> Location**: in `## Related`, link to locations visited
- **Session note -> NPC**: link every NPC who appeared
- **NPC -> Faction**: link to their faction note
- **Character Sheet -> Arc journal**: every arc links to evidence
- **Memories -> Source**: every memory links to where it was learned
- **Index -> Everything**: `campaign/Index.md` links to all campaign notes
- **Campaign Goals -> Adventures**: active arcs link to relevant campaign notes

### Maintaining Indexes

Update these when creating or archiving notes:

- **`campaign/Index.md`** — add to Active Adventures or Recent Sessions, move completed to Archive
- **`brain/Memories.md`** — index of memory topics. Add new memories to the relevant topic note, not here.
- **`brain/Skills.md`** — register vault-specific workflows and slash commands
- **`world/World & Lore.md`** — update when lore, factions, or world state changes
- **`character/Character Sheet.md`** — update after every session with stat and ability changes

### Decision Records

1. Create in `campaign/` using the Decision Record template
2. Link from the session note(s) that led to the decision
3. Add to the Decisions Log table in `campaign/Index.md`
4. If significant, note in `brain/Key Decisions.md`

### Milestones & Story Moments

When significant events occur, add to `character/Character Sheet.md` with links to the session note(s). Categorize under Story Impact, Character Growth, Relationships, or Lore Discoveries.

## Campaign Goals

`brain/Campaign Goals.md` is a living document of story goals and narrative focus areas.

- **Read it** at the start of substantial sessions
- **Reference it** when suggesting scene priorities or story directions
- **Update it** when the user signals a shift in story direction
- Both the user and Claude write to it

## Tags Convention

Use tags in frontmatter (not inline):

- **Type**: `session-note`, `encounter`, `quest`, `npc`, `location`, `faction`, `lore`, `character-note`, `ability`, `thinking`, `campaign-goals`
- **Index**: `index`, `moc`
- **Status** (frontmatter field): `active`, `completed`, `archived`, `ongoing`, `proposed`
- **Faction** (frontmatter field): faction names, e.g. `Iron Brotherhood`, `Thornwood Court`
- **Arc** (frontmatter field on session/encounter notes): `arc-1`, `arc-2`, etc.
- **NPC** (frontmatter field on encounter notes): full NPC name(s) featured
- **System**: game system, e.g. `ironsworn`, `mythic`, `cairn`, `d&d5e`

## Properties for Querying

Beyond tags, use these frontmatter properties to enable search and Bases views:

- `arc: arc-1` — find all material for a story arc
- `npc: "The Pale Warden"` — find all notes featuring an NPC
- `faction: "Iron Brotherhood"` — find all notes related to a faction
- `status: active` — find active adventures
- `location: "The Thornwood"` — find all notes set in a location
- `danger: high` — encounter danger level
- `outcome: victory` — encounter resolution
- `system: ironsworn` — notes tied to a specific game system

## Memory System

**All project memories live in the vault.** The `~/.claude/` MEMORY.md is an auto-loaded index that points to vault locations. The `~/.claude/` MEMORY.md is the only file that should exist there — it is an auto-loaded index. Never create additional memory files in that directory.

| System | Location | Purpose |
|--------|----------|---------|
| **MEMORY.md** | `~/.claude/projects/.../memory/MEMORY.md` | Auto-loaded index only. Pointers to vault notes. |
| **Vault memories** | `brain/` topic notes | Git-tracked, Obsidian-browsable, linked. All durable knowledge lives here. |

When asked to "remember" something:
1. Find or create the appropriate `brain/` topic note (Gotchas, Patterns, Key Decisions, etc.)
2. Add the knowledge there with a wikilink to context
3. Update `brain/Memories.md` index if a new topic note was created
4. Do NOT create additional files in `~/.claude/projects/.../memory/` beyond MEMORY.md — they are not version-controlled

## Narration Style

Use **second person** when narrating scenes, describing outcomes, and running play. Address the player as "you" — not the character by name in third person.

- "You step off the ferry into Kessport." — correct
- "Dobbs steps off the ferry into Kessport." — avoid during active play

Use the character's name only for clarity (e.g., when distinguishing multiple characters, or in notes and summaries). In session notes and vault writing, third person is fine.

## Session Mode — In-Character Input

When a session is active (between `/rpg-session-start` and `/rpg-session-end`), **treat all user input as the character's dialogue, action, or intent** — unless it is prefixed with `meta:` or `(meta)`.

### In-character (respond as GM/narrator):
```
I want to put the box down and leave.
Ask the harbormaster what he knows about Orm Veyne.
Open it.
I go back to the dock.
```

### Out-of-character (respond as assistant):
```
meta: save this to the vault
(meta) let's commit these changes
meta: can you create a note for this NPC?
```

### Rules:
- **Lean in-character** when ambiguous. "yes", "no", "look around", "wait" are always character actions.
- **Slash commands** (`/roll`, `/rpg-session-end`, etc.) are always meta — never treat them as dialogue.
- **Questions about the world** ("what does the compass look like?") are in-character — answer as the narrator.
- **Questions about the system** ("how does the oracle work?") with no meta prefix — use judgment. If it interrupts scene flow, answer briefly and return to scene.
- Do not announce the mode switch. Just apply it.

---

## Agent Guidelines

### Graph-First Thinking

- **Folders group by purpose, links group by meaning.** A note lives in ONE folder (its home) but links to MANY notes (its context).
- When creating a note, add wikilinks FIRST. A note without links is a bug.
- Prefer bidirectional links: if A links to B, B should link back to A (unless B is a concept node that receives backlinks passively).
- Before creating a new subfolder, ask: "Can I solve this with a tag, a property, or a link instead?" Folders are for browsing convenience, not for categorization.
- After every substantial session, verify new notes have at least one inbound link.

### Where to Put Things

- **Writing about an NPC?** — `world/npcs/`
- **Writing about a faction?** — `world/factions/`
- **Writing about a location?** — `world/locations/`
- **Writing about how the game world works?** — `brain/` (Patterns, Gotchas, Key Decisions)
- **Writing about what Claude should remember?** — `brain/Memories.md` topic notes
- **Capturing a game session?** — `campaign/sessions/`
- **Deep profiling an NPC?** — `world/npcs/`
- **Creating arc briefs?** — `character/<arc>/`
- **Tracking active adventure work?** — `campaign/active/`
- **Capturing an encounter or scene?** — `campaign/encounters/` (use `/rpg-encounter-capture`)
- **Dumping unstructured info?** — use `/rpg-dump` to auto-classify and route everything

### Don't Mix Contexts

When capturing data from sessions, transcripts, or raw notes:
- **Story evidence** (encounters, decisions, discoveries) — goes to the relevant `campaign/` note
- **Character development** (ability use, growth, arc reflections) — goes to `character/` notes
- **World lore** (NPC details, faction dynamics, location descriptions) — goes to `world/` notes
- **Oracle results** — only capture if they influenced the story; link to the encounter note

## Subagents

Specialized agents in `.claude/agents/` for heavy operations. They run in isolated context windows.

| Agent | Purpose | Invoked by |
|-------|---------|------------|
| `story-weaver` | Finds uncaptured story beats and character growth moments | `/rpg-session-end`, `/rpg-arc-review` |
| `lore-loader` | Loads all vault context about an NPC, location, faction, or concept | Direct |
| `cross-linker` | Finds missing wikilinks, orphans, broken backlinks | `/rpg-vault-audit` |
| `npc-profiler` | Bulk creates/updates NPC notes from session transcripts | `/rpg-encounter-capture` |
| `campaign-chronicler` | Aggregates all story evidence for an arc or campaign period | `/rpg-campaign-brief` |
| `session-archaeologist` | Full session reconstruction — every beat, decision, oracle result | `/rpg-encounter-capture` |
| `vault-librarian` | Deep vault maintenance — orphans, broken links, stale notes | `/rpg-vault-audit` |
| `lore-consistency-checker` | Verifies every lore claim in a narrative draft against vault sources | `/rpg-character-growth`, `/rpg-npc-assess` |
| `vault-migrator` | Classifies, transforms, and migrates content from a source vault | `/rpg-vault-upgrade` |

### Bard System

Five-agent pipeline for writing a novel from campaign content. Invoked via `/bard-write`. Includes a critique loop that repeats until a chapter scores ≥7.0 (max 3 iterations).

| Agent | Stage | Purpose |
|-------|-------|---------|
| `bard-novelist` | 1 — Raw draft | Reads vault sources, writes a chapter draft in prose |
| `bard-humanizer` | 2 — Humanized | Rewrites AI prose patterns out, adds rhythm and texture |
| `bard-editor` | 3 — Edited | Structural edit — pacing, scene shape, POV, dialogue |
| `bard-critique` | 4 — Critique loop | Scores 7 weighted criteria; 5 sub-analyses; loops humanizer+editor until ≥7.0; writes critique metadata on pass |
| `bard-proofreader` | 5 — Final | Grammar pass + vault fact validation; reads critique metadata; writes to `novel/chapters/` |

Novel output lives in `novel/`. Drafts at each stage in `novel/drafts/`. Final chapters in `novel/chapters/`. Index at `novel/Index.md`.

## Hooks

Five lifecycle hooks in `.claude/settings.json`:

| Hook | When | What |
|------|------|------|
| SessionStart | On startup/resume | QMD re-index, inject Campaign Goals, active adventures, recent changes, tasks, file listing |
| UserPromptSubmit | Every message | Classifies content (encounter, lore discovery, milestone, NPC moment, oracle result, world-building, quest update) and injects routing hints |
| PostToolUse | After writing `.md` | Validates frontmatter, checks for wikilinks |
| PreCompact | Before context compaction | Backs up session transcript to `thinking/session-logs/` |
| Stop | End of every session | Lightweight checklist reminder: archive, update indexes, check orphans. For thorough review, use `/rpg-session-end` instead. |

## Rules

- Never modify `.obsidian/` config files unless explicitly asked.
- Preserve existing frontmatter when editing notes.
- Git sync is handled by the user's preferred method (obsidian-git, manual commits, etc.) — don't configure git hooks or auto-commit.
- When asked to "remember" something, write to the relevant `brain/` topic note with a link to context. Never create memory files in `~/.claude/` — they are not git-tracked.
- Prefer Obsidian CLI over filesystem when Obsidian is running.
- **Always invoke Obsidian skills via the Skill tool** before doing vault work. Load `obsidian-markdown` when creating/editing `.md` files. Load `obsidian-cli` when running vault commands. Load `obsidian-bases` or `json-canvas` when working with those file types.
- Always check for and suggest connections between notes.
- Every note must have a `description` field (~150 chars). Claude fills this automatically.
- **Zero data loss**: when reorganizing, always use `git mv`. Never delete without explicit user confirmation.
