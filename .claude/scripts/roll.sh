#!/usr/bin/env python3
"""Dice roller. Usage: roll.sh [XdY]  e.g. roll.sh 2d6 or roll.sh d20"""
import random, re, sys

args = sys.argv[1].strip() if len(sys.argv) > 1 else ""
match = re.match(r"(\d*)d(\d+)", args, re.IGNORECASE)
if not match:
    print("Usage: roll.sh XdY  (e.g. roll.sh 2d6, roll.sh d20)")
    sys.exit(1)

n = int(match.group(1)) if match.group(1) else 1
sides = int(match.group(2))
rolls = [random.randint(1, sides) for _ in range(n)]
total = sum(rolls)
print(f"{n}d{sides}: {rolls} = {total}")
