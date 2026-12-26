"""09 / Code your own agent. Run from this folder with py -3 run.py or python3 run.py."""

import sys
from pathlib import Path

print("09 / Code your own agent")
guide = Path(__file__).with_name("Prompts.txt").read_text(encoding="utf-8")
starter, *prompts = guide.split("## ")
print(starter)
for number, prompt in enumerate(prompts, 1):
    if input(f"Enter for prompt {number} or q to finish: ").strip().lower() == "q":
        break
    print(prompt)
print("Use Start-here.html for copy buttons or Prompts.txt to resume at any step.")
print("\nNext folder: 10-Review")
