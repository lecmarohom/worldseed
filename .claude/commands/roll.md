---
description: "Roll dice using standard notation (e.g. 2d6, 1d20, 4d6). Infers dice from context if no argument given. Shows individual die results, total, and oracle interpretation if applicable."
---

Roll dice. Arguments are optional.

## Instructions

1. **Determine dice notation:**
   - If `$ARGUMENTS` contains a valid dice expression (`2d6`, `d20`, etc.) — use it.
   - If `$ARGUMENTS` is empty or absent — **infer from context**:
     - Check `character/Character Sheet.md` for the active oracle system
     - Use the oracle's native die: Two Dice → `2d6`, MUNE → `d6`, Mythic GME → `d100`
     - If no oracle is active and no context clue exists, default to `2d6`
   - Accept formats: `2d6`, `2D6`, `d20`, `D20` (omitted count = 1).

2. **Roll** using Bash:

```bash
python3 -c "
import random, re, sys
args = '$ARGUMENTS'.strip()
match = re.match(r'(\d*)d(\d+)', args, re.IGNORECASE)
if not match:
    print('Usage: /roll XdY  (e.g. /roll 2d6, /roll d20)')
    sys.exit(1)
n = int(match.group(1)) if match.group(1) else 1
sides = int(match.group(2))
rolls = [random.randint(1, sides) for _ in range(n)]
total = sum(rolls)
print(f'{n}d{sides}: [{\", \".join(str(r) for r in rolls)}] = {total}')
"
```

3. **Display** the result clearly:
   - Show notation, individual die values, and total
   - Example: `2d6: [4, 3] = 7`

4. **Interpret** if the roll maps to the active oracle. Check `character/Character Sheet.md` for the oracle system in use, then apply:

   **Two Dice (2d6)**
   | Total | Result |
   |-------|--------|
   | 10+   | Yes, and |
   | 7–9   | Yes, but |
   | 4–6   | No, but |
   | 3–    | No, and |

   **MUNE (d6)**
   | Roll | Result |
   |------|--------|
   | 4–6  | Yes |
   | 1–3  | No |
   On a natural 1 or 6: add a twist (complication on 1, boon on 6). Apply "but/and" only when dramatically interesting.

   **Mythic GME (d100)**
   Compare against the active likelihood threshold:
   | Likelihood | Threshold |
   |------------|-----------|
   | Certain | ≤90 |
   | Likely | ≤75 |
   | 50-50 | ≤50 |
   | Unlikely | ≤25 |
   | Near Impossible | ≤10 |
   Roll ≤ threshold = Yes. Roll > threshold = No. Add "and/but" based on how far from threshold.
   Check for Random Event: if doubles and both digits ≤ current Chaos Factor, a random event triggers.

   Only show oracle interpretation when a yes/no question is active in the current scene. Skip it for damage rolls, stat checks, random tables, etc.

5. **Keep it brief.** One line for the roll, one line for the interpretation (if applicable). No preamble.
