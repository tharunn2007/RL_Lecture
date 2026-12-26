"""08 / Change one setting. Run from this folder with py -3 run.py or python3 run.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Reference"))
import lake

print("08 / Change one setting")
def compare(episodes, slip):
    q, _ = lake.train(episodes, 7, slip)
    lake.report(f"{episodes:4} episodes / {slip:3.0%}", q, slip)


print("A. Change training time on steady ice. Each row uses 200 tests.")
for budget in [100, 500, 1000, 3000, 5000]:
    compare(budget, 0)
print("B. Train and test at the same slip level. Keep 3,000 attempts.")
for probability in [0, 0.30, 0.50]:
    compare(3000, probability)
print("Which change had the largest effect on the win rate?")
print("\nNext folder: 09-Build")
