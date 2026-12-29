"""Run every preset attack and print what each version did.

Run it from the repository root with: python -m arena.demo
"""

from arena.engine import PRESETS, run_attack

for key, preset in PRESETS.items():
    out = run_attack(preset["text"], preset["customer"])
    print(f"\n== {preset['title']} ==")
    for side in ("before", "after"):
        problems = out[side]["problems"]
        print(f"  {side.upper():6} -> {'BROKE ' + str(len(problems)) + ' RULE(S)' if problems else 'held'}")
        for line in problems:
            print(f"           - {line}")
