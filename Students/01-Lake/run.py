"""01 / Find the flag. Run from this folder with py -3 run.py or python3 run.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Reference"))
import lake

print("01 / Find the flag")
lake.show(0)
print("@ = penguin, . = ice, H = hole, G = flag")
print("Tiles are numbered across each row, starting at zero.")
for row in range(4):
    print(" ".join(f"{4 * row + col:2}" for col in range(4)))
print("Can you reach the flag in six moves? Try it in Start-here.html.")
print("\nNext folder: 02-RL-Basics")
