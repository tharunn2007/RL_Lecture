"""02 / Name each part. Run from this folder with py -3 run.py or python3 run.py."""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Reference"))
import lake

print("02 / Name each part")
print("Agent = penguin. Environment = lake. State = current tile.")
print("Actions = up, right, down, left. Policy = how we choose a move.")
print("Reward = +1 at the goal, 0 elsewhere. An episode is one attempt.")
state = 1
action = lake.MOVES.index("down")
new_state, reward, done, _ = lake.step(state, action, 0, random.Random(7))
print(f"Tile {state} + down -> tile {new_state}, reward {reward}, episode over? {done}")
print("Why did this attempt end?")
print("\nNext folder: 03-Play")
