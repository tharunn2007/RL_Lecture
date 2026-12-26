# Frost Lake student lab

Open [Start-here.html](Start-here.html) locally and try to reach the flag. What happens when you hit a hole? Write down a route before running the agent.

[Setup by operating system](00-Setup.md) · [Printable lab](Student-lab.pdf) · [Live training controls](06-Train/Live-training.md)

## Work through the lake

Keep the numbered folders beside [Reference](Reference). Open a terminal in each numbered folder and run `python3 run.py` on Linux or macOS, or `py -3 run.py` on Windows.

| Step | What to try |
| --- | --- |
| [01 · Lake](01-Lake/run.py) | Find the start, holes and goal by tile number. |
| [02 · RL basics](02-RL-Basics/run.py) | Name the state, action, reward and next state for one move. |
| [03 · Play](03-Play/run.py) | Use W, A, S and D to move. Press Enter after each move. |
| [04 · Baseline](04-Baseline/run.py) | Record how often the random policy wins. |
| [05 · Q-update](05-Q-Update/run.py) | Predict how reaching the flag changes the value of the preceding move. |
| [06 · Train](06-Train/run.py) | Compare the first and last 100 training attempts. Then check the separate test results. |
| [07 · Slips](07-Slips/run.py) | Watch for a difference between intended and actual movement. |
| [08 · Experiments](08-Experiments/run.py) | Change training time or slip probability, keeping the other fixed. |
| [09 · Build](09-Build/Prompts.txt) | Follow the prompts to build your own agent. |
| [10 · Review](10-Review/run.py) | Answer each question before revealing the explanation. |

For steps 06 and 07, append `--terminal` to skip the animation. The [coaching skill](frost-lake-coach/SKILL.md) is optional.

## Record your evidence

Use step 08 to fill in the table. Check that goals, holes and timeouts add up to 200 in each row.

| Training episodes | Slip probability | Goals | Holes | Timeouts | Win rate |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | 0% | | | | |
| 3,000 | 0% | | | | |
| 3,000 | 30% | | | | |
| 3,000 | 50% | | | | |

Which two rows isolate the effect of training time? Explain one change in win rate using the recorded outcomes. Continue with the [take-home exercises](10-Review/Take-home.pdf).
