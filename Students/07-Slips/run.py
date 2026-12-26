"""07 / Turn on slippery ice. Run from this folder with py -3 run.py or python3 run.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Reference"))
import lake
from live import train_live

print("07 / Turn on slippery ice")
steady, _ = lake.train(3000, 7, 0)
slippery, _ = train_live(3000, 7, 0.30) if "--terminal" not in sys.argv else lake.train(3000, 7, 0.30)
print("Each action has a 30% chance of turning sideways. 200 tests per row.")
lake.report("Steady policy / steady", steady, 0)
lake.report("Steady policy / slips", steady, 0.30)
lake.report("Retrained / slips", slippery, 0.30)
print("Where did the steady policy first slide sideways?")
lake.replay(steady, 10001, 0.30)
print("\nNext folder: 08-Experiments")
