"""06 / Train for 3,000 episodes. Run from this folder with py -3 run.py or python3 run.py."""

import time
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Reference"))
import lake
from live import train_live

print("06 / Train for 3,000 episodes")
start = time.perf_counter()
q, wins = train_live(3000, 7, 0) if "--terminal" not in sys.argv else lake.train(3000, 7, 0)
print(f"3,000 training attempts (including visualization) in {time.perf_counter() - start:.3f} seconds.")
print("Wins in first and last 100 attempts:", sum(wins[:100]), sum(wins[-100:]))
print("Frozen policy. 200 tests per row.")
lake.report("Random", None, 0)
lake.report("Trained", q, 0)
print("Policy: ^ up, > right, v down, < left, H hole, G goal")
for row in range(4):
    symbols = []
    for state in range(4 * row, 4 * row + 4):
        tile = lake.tile(state)
        symbols.append(tile if tile in "HG" else "^>v<"[lake.greedy(q, state)])
    print(" ".join(symbols))
lake.replay(q, 10001, 0)
print("\nNext folder: 07-Slips")
