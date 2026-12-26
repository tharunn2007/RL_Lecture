"""03 / Play by hand. Run from this folder with py -3 run.py or python3 run.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Reference"))
import lake

print("03 / Play by hand")
lake.play()
print("\nNext folder: 04-Baseline")
