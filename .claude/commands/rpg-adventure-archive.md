# Adventure Archive

Move a completed adventure from `campaign/active/` to `campaign/archive/YYYY/` and update all indexes.

## Usage

```
/rpg-adventure-archive <adventure name>
```

## Workflow

### 1. Find the Note

Search `campaign/active/` for the adventure name. Confirm with the user before proceeding.

### 2. Update Frontmatter

- Set `status: completed`
- Verify `arc` property is set correctly
- Verify `description` reflects the final state

### 3. Move the File

```bash
git mv "campaign/active/<Note>.md" "campaign/archive/YYYY/"
```

Use the year from the note's `date` field.

### 4. Update Indexes

- **`campaign/Index.md`**: Move from Active Adventures to the appropriate Completed arc section
- **`brain/Campaign Goals.md`**: Mark as completed in Current Focus if listed there
- **`character/Character Sheet.md`**: Verify the adventure is captured in the relevant arc's milestones
- **`brain/Memories.md`**: Update Recent Context if the adventure is mentioned as "in progress"

### 5. Verify

- Run a quick check that no wikilinks are broken (Obsidian resolves by name, so moves shouldn't break links)
- Confirm the Campaign Dashboard Base shows the note in "Completed" view, not "Active Adventures"

## Important

- Always use `git mv` — never copy+delete
- Don't archive without user confirmation
- If the adventure has sub-notes (like a major encounter that spawned follow-up notes), ask if those should move too
