---
description: "First-time world setup. Walk the user through world creation prompts and seed the vault with Campaign Goals, a starting adventure, and World & Lore."
---

A new world. No sessions, no campaigns, no history yet.

Walk the user through the following prompts — one at a time or all at once if they prefer. Present each section as a conversational invitation, not a form. Incomplete answers are fine; use `—` as a placeholder and note it as something to discover during play.

---

## World Creation Prompts

Ask the user about these. Bold text is the question; the italics beneath are examples and riffs to spark imagination. Encourage them to answer in any order or skip what they don't know yet.

---

### 1. The World

**What do you call this place — or what does it feel like?**

*A name (The Shattered Reach, the Vaelric Empire, the Known World, the Outlands...) or just a vibe ("it's dying", "it's ancient and strange", "it's a frontier no one's mapped").*

*If you don't have a name yet, describe what you'd see standing in the middle of it. What's the sky like? What's underfoot?*

---

### 2. The Genre & Tone

**Pick a feel. What kind of story is this?**

Offer these as loose categories — they can mix and match:

| Vibe | Examples |
|------|---------|
| **Sword & Sorcery** | Lone wanderer, ancient ruins, corrupted magic, pulp danger |
| **Dark Fantasy** | Brutal world, grey morality, power costs something, no clean victories |
| **Mythic Saga** | Fate, prophecy, gods who meddle, the weight of legend |
| **Hopeful Adventure** | Danger but warmth, found family, something worth fighting for |
| **Grim Survival** | Scarcity, hard choices, the world wants you dead |
| **Political Intrigue** | Factions, betrayal, information as power, no one is innocent |
| **Weird & Strange** | Wrong geometry, impossible creatures, reality as unreliable narrator |
| **Space Opera** | Vast distances, alien cultures, ships as characters, empire vs. frontier |
| **Post-Apocalyptic** | The world already ended; this is what survived |
| **Cozy / Low Stakes** | Community, small problems, warmth, the everyday made meaningful |

**Then: pick 3–5 tone keywords.** Single words or short phrases that describe the *feeling*:

> gritty · mythic · lonely · hopeful · doomed · strange · brutal · wondrous · intimate · sprawling · claustrophobic · ancient · fresh · melancholy · defiant · hungry · slow-burning · dangerous · weird · gorgeous

---

### 3. The Wound

**What broke this world — or what threatens to break it?**

*Every good setting has a wound: something that happened, something that's happening, or something coming. It creates the pressure that makes stories move.*

Examples to prompt:
- An empire collapsed and no one agrees on what comes next
- A god died (or woke up)
- Magic costs something it didn't used to
- A plague, a war, a wall that's crumbling, a sun that's dimming
- Something was sealed away and the seal is failing
- A people were erased from history; only you remember
- The wound is personal — it happened to *you*, and the world reflects it

*The wound doesn't have to be catastrophic. It can be local and specific: a town, a bloodline, a single broken promise that split everything.*

---

### 4. Your Character

**Who are you in this world?**

*Role, background, and what makes you the protagonist of this specific story.*

Guide rails:
- **What is your name?** (Or what are you called?)
- **What do you do?** (Wandering sword, hedge witch, exiled noble, debt-runner, bone-reader, failed priest, former soldier, thief with principles...)
- **What do you want?** (Power, answers, safety, revenge, belonging, redemption, to be left alone...)
- **What do you carry?** (A debt, a secret, a wound, a vow, a thing that can't be destroyed...)
- **What makes you dangerous?** What makes you vulnerable?

*You don't need all of this now. Start with a name and a role; the rest will emerge.*

---

### 5. The Hook

**What pulls you into the first scene?**

*The world exists. You exist. What makes today the day the story starts?*

Examples:
- A job goes wrong in a way you didn't expect
- Someone you trust is dead, missing, or lying
- You find something you weren't supposed to find
- A door opens that shouldn't exist
- You are given an offer you can't refuse (and probably shouldn't accept)
- You've been running from something and it finally catches up
- You arrive somewhere new and something is already wrong
- A stranger hands you an object and dies before explaining
- You wake up in the wrong place with the wrong memories

*The hook is a first scene, not a full plot. It just needs to get you into motion.*

---

### 6. The World's Texture

**A few details to make it feel real. Answer any that spark something:**

- What do people fear here, quietly, that they don't say aloud?
- What does power look like? (Armies? Magic? Money? Bloodline? Information?)
- Who is forgotten or erased? Who has no voice in the official story?
- What's beautiful here, even in the darkness?
- What's one thing that surprised you about this world when you imagined it?

---

### 7. Inspirations

**What does this remind you of? What are you drawing from?**

*Books, games, films, other campaigns, vibes, aesthetics, a song. Nothing is too obscure.*

Examples: *Ursula Le Guin's Earthsea / Blades in the Dark / that one D&D campaign that ended badly / Andor / a fog-covered mountain I saw once / Final Fantasy Tactics energy*

---

### 8. Game System & Oracle

Two related but distinct questions. Answer one, both, or neither.

#### 8a. RPG System

**What rules are you using for the game itself?**

Common solo-friendly systems: Ironsworn · Starforged · Cairn · Into the Odd · Scarlet Heroes · Savage Worlds · D&D 5e · systemless

*If you're running systemless or haven't decided, that's fine — say so. Note it as TBD.*

#### 8b. Oracle / Resolution System

**How do you resolve uncertain outcomes?**

This is how you answer yes/no questions and introduce surprise. Present these options:

| Option | System | Feel |
|--------|--------|------|
| **A** | **Two Dice (2d6)** | Dead simple. Four outcomes: Yes-and / Yes-but / No-but / No-and. +1 if odds favor you, −1 if they don't. |
| **B** | **MUNE** | Roll d6. 4+ = Yes. On 1 or 6, add a twist. Minimal bookkeeping. |
| **C** | **Mythic GME** | d100 against likelihood table. Tracks a Chaos Factor. More texture, more rules. |
| **D** | **System's own oracle** | Use whatever resolution the RPG system provides (Ironsworn moves, etc.) |
| **E** | **None / decide later** | Placeholder — note it as TBD |

*Oracle and RPG system are independent. You can run Cairn with Mythic GME, or Ironsworn with Two Dice, or anything with anything.*

---

## After Collecting Answers

Once you have the user's responses (partial answers are fine), do the following. **Every note must contain wikilinks — a note without links is a bug.**

Create the files in this order so that links resolve correctly.

---

### 1. Create `brain/Campaign Goals.md`

Seed it with:
- The world name/feel as the campaign title
- The wound as the **Central Tension**
- The character's want as the **Character Arc Goal**
- Tone keywords as a **Tone** block
- A placeholder **Current Arc** based on the hook

**Required links:**
- `[[World & Lore]]` — under Central Tension or in a Related section
- `[[Character Sheet]]` — under Character Arc Goal
- `[[<Adventure Name>]]` — the starting adventure, under Current Arc
- `[[campaign/Index]]` — in a Related or Navigation section

---

### 2. Create `world/World & Lore.md`

Seed it with:
- World name and genre
- A brief lore summary (2–4 sentences synthesized from the wound, texture, and genre)
- Stubs for NPCs, Factions, and Locations (empty, ready to fill)
- A **The Wound** section

**Required links:**
- `[[Campaign Goals]]` — under The Wound or in a Related section
- `[[<Adventure Name>]]` — the starting adventure, under a **Current Events** or **Active Threads** stub
- `[[Character Sheet]]` — under a **Known Characters** or **People** stub

---

### 3. Create the starting adventure in `campaign/active/`

Named after the hook. Include:
- The inciting situation from the hook
- The character's immediate want
- 2–3 **Open Threads** generated from the hook and wound

**Required links:**
- `[[Campaign Goals]]` — at the top or in Related
- `[[World & Lore]]` — in Related
- `[[Character Sheet]]` — in Related
- `[[campaign/Index]]` — in Related

---

### 4. Create `campaign/Index.md`

With:
- The starting adventure listed under **Active Adventures** as a `[[wikilink]]`
- Empty **Recent Sessions** and **Archive** sections

**Required links:**
- `[[<Adventure Name>]]` — wikilink, not plain text
- `[[Campaign Goals]]` — in a header or Related section
- `[[World & Lore]]` — in a header or Related section
- `[[Character Sheet]]` — in a header or Related section

---

### 5. Create `character/Character Sheet.md`

Seed it with the character name, role, want, and what they carry. Include `system` in frontmatter if chosen.

**Required links:**
- `[[<Adventure Name>]]` — under a **Current Story** or **Active Arc** section
- `[[Campaign Goals]]` — under Current Story
- `[[World & Lore]]` — in a Related section
- `[[campaign/Index]]` — in a Related or Navigation section
- `[[<Oracle Note>]]` — under a **System** section, if an oracle was chosen

---

### 6. Create `reference/<Oracle Name>.md` *(if oracle chosen)*

If the user selected an oracle system (options A, B, or C), create a reference note in `reference/` with:
- The full resolution table
- The likelihood modifier rules
- A **When to Roll** guideline (roll only when outcome is uncertain and both yes and no would be interesting)

Pre-built content for each option:

**Option A — Two Dice (2d6)**
| Roll | Result |
|------|--------|
| 10+ | Yes, and |
| 7–9 | Yes, but |
| 4–6 | No, but |
| 3– | No, and |
Modifier: +1 if odds favor you, −1 if they don't.

**Option B — MUNE**
Roll d6. 4+ = Yes. On a natural 1 or 6, add a twist (complication or boon). Apply "but/and" only when dramatically interesting.

**Option C — Mythic GME**
Roll d100 against likelihood: Certain (≤90) / Likely (≤75) / 50-50 (≤50) / Unlikely (≤25) / Near Impossible (≤10). Track Chaos Factor (1–9, starts at 5). On doubles below the Chaos Factor, trigger a Random Event.

**Required links:**
- `[[Campaign Goals]]`
- `[[<Adventure Name>]]`

---

### Link graph after world creation

Every generated note should be reachable from every other generated note within two hops. The minimum graph at world creation:

```
Campaign Goals ←→ World & Lore
Campaign Goals ←→ Character Sheet
Campaign Goals ←→ <Adventure>
Campaign Goals ←→ campaign/Index
World & Lore   ←→ <Adventure>
World & Lore   ←→ Character Sheet
<Adventure>    ←→ Character Sheet
<Adventure>    ←→ campaign/Index
Character Sheet ←→ campaign/Index
```

---

### 7. Offer a first scene

Based on the hook, suggest an opening scene. Keep it tight: one location, one problem, one unknown. Offer to run it immediately or let the user set up first.

---

## Tone

This is a creative act, not a form. Be warm, evocative, curious. Ask follow-up questions when something is interesting. If the user gives you a single word ("dark", "revenge", "sea"), riff on it — offer possibilities, don't demand elaboration. The goal is to get them into the first scene, not to have a complete worldbook.

When in doubt: start with the hook. Everything else can be discovered during play.
