"""04 / Test random moves. Run from this folder with py -3 run.py or python3 run.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Reference"))
import lake

print("04 / Test random moves")
print("How often will random moves reach the goal in 200 tests?")
lake.report("Random", None, 0)
q, wins = lake.train(20, 7, 0)
print("Goals in 20 training attempts:", sum(wins))
lake.report("After 20 attempts", q, 0)
print("With all scores tied, the agent picks Up and stays at the wall.")
print("\nNext folder: 05-Q-Update")
