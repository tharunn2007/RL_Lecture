"""05 / Update two scores. Run from this folder with py -3 run.py or python3 run.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Reference"))
import lake

print("05 / Update two scores")
q = [[0.0] * 4 for _ in range(16)]
print("16 tiles x 4 actions = 64 scores, all initially zero.")
right = lake.MOVES.index("right")
down = lake.MOVES.index("down")
lake.update(q, 14, right, 1, 15, True)
print(f"14 -> 15: reward 1. Right at 14 now scores {q[14][right]:.2f}.")
lake.update(q, 10, down, 0, 14, False)
print(f"10 -> 14 on a later visit: reward 0. Down at 10 now scores {q[10][down]:.3f}.")
print("The second score includes the value of a future reward.")
print("\nNext folder: 06-Train")
