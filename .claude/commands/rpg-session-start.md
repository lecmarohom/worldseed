---
description: "Session kickoff. Load today's context, review last session, surface open quests, and identify scene priorities. If no campaign exists yet, routes to world creation."
---

## Step 0 — Check for existing campaign

Before loading any context, check whether a campaign exists:

- Does `campaign/Index.md` exist?
- Is there anything in `campaign/active/` or `campaign/sessions/`?
- Does `brain/Campaign Goals.md` exist with content beyond the default placeholder?

**If no campaign exists** (all checks are empty or missing):

> [!note] No world yet
> It looks like this vault is fresh — there are no campaigns, sessions, or active adventures yet.
>
> Let's build your world first. Run `/rpg-world-create` to set up your setting, character, and opening scene.

Stop here. Do not continue with the steps below.

---

## Step 1–7 — Standard session kickoff (existing campaign)

Only run these if a campaign already exists.

1. Read `Home.md` for current dashboard state
2. Read `brain/Campaign Goals.md` for current story arcs and goals
3. Check `campaign/Index.md` for active adventures
4. Read the most recent session note in `campaign/sessions/` if one exists
5. List open tasks: `obsidian tasks daily todo`
6. Check recent git activity: `git log --oneline --since="48 hours ago" --no-merges`
7. Check for any unlinked notes or inbox items needing processing

Present a structured session kickoff summary:
- **Last Session**: what happened (from most recent session note)
- **Active Adventures**: current quests in campaign/active/ with their status
- **Open Threads**: unresolved plot threads, pending oracle questions, NPC interactions
- **Campaign Goals Alignment**: how active work maps to current story arcs
- **Suggested Focus**: what scene or encounter to prioritize based on goals + open threads

Keep it concise. This is a quick orientation, not a deep dive.

At the end of the summary, add a single line to signal session mode is active:

> *Session mode active — your inputs are Dobbs' actions. Prefix with `meta:` to step out.*
