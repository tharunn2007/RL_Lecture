# Frost Lake — Reinforcement Learning Workshop

## 00 — Preparation

See [student setup by operating system and Linux distribution](../Students/00-Setup.md).

Open `../Students/Start-here.html` in a browser. Demonstrate Right, Down to fall into a hole. Reset and demonstrate Right, Right, Down, Down, Down, Right to reach the goal.

Ask students how a computer could discover the route through trial and error.

Extract the full student ZIP. Open the numbered folders in order. Keep `Reference` alongside them. Use Python 3.10+.

| System | Check Python | Execute inside each folder |
|---|---|---|
| Windows | `py -3 --version` | `py -3 run.py` |
| Linux | `python3 --version` | `python3 run.py` |
| macOS | `python3 --version` | `python3 run.py` |

Windows alternative: `python run.py`.

Open a terminal from the Windows Explorer address bar by entering `cmd`. On Linux, right-click the folder and select Open in Terminal. On macOS, type `cd ` in Terminal, drag the folder into it, and press Return.

## Live training (folders 06 and 07)

Open the run.py file and use Run Without Debugging (Ctrl+F5) in VS Code, or run it in a terminal. A live graphical window displays the penguin, current episode, actual direction, reward, epsilon, success rates and learned Q-values. The terminal prints a numerical line for every episode.

- Selected episodes (default): animates the first three, every 250th and the final episode. All 3,000 episodes are trained.
- Every move: animates all transitions; the full run takes much longer.
- Fast: runs without animation during training, then shows the learned replay.
- Pause / Resume: pause the live training display.
- Close view: continue training in the terminal. At completion close the window to see the final terminal report.

The live window uses Python's Tkinter module. Check it with `python3 -m tkinter` on Linux/macOS or `py -3 -m tkinter` on Windows. Standard Python installations often include Tkinter. On Ubuntu/Debian install `python3-tk` if needed; on Fedora install `python3-tkinter`. On macOS or Windows use a Python installer with Tk support. If no graphical window is available, the numerical training proceeds automatically. You can also pass `--terminal` to run.py in folders 06 and 07.

## 01-Lake — Explore the environment

**Timing:** 0-2 min

Open [run.py](../Students/01-Lake/run.py). Run the appropriate command above.

### What the code does

lake.show(0) prints the map. A loop labels the 16 positions from 0 through 15.

### Expected output (summary)

```text
@ . . H
. H . .
. . . H
H . . G
```

### What to explain and demonstrate

Point out the penguin, four holes and the flag. The state is a tile number. Ask students to predict a six-move route.

## 02-RL-Basics — Name the interaction

**Timing:** 2-4 min

Open [run.py](../Students/02-RL-Basics/run.py). Run the appropriate command above.

### What the code does

lake.step(state, action, slip, rng) returns the next state, reward, terminal flag and actual direction.

### Expected output (summary)

```text
Tile 1 + down -> tile 5
Reward 0; episode over? True
```

### What to explain and demonstrate

The agent acts, the environment responds, and the agent observes the reward. Ask why a hole ends the episode even with reward zero.

## 03-Play — Be the agent

**Timing:** 4-5 min

Open [run.py](../Students/03-Play/run.py). Run the appropriate command above.

### What the code does

lake.play() reads w/a/s/d, applies each movement and prints the new tile and reward. A hole, goal or 40-move limit ends play. Use q to quit.

### Expected output (summary)

```text
d, s -> Hole!
d, d, s, s, s, d -> Goal!
```

### What to explain and demonstrate

Type one letter and Enter at a time. Restart the script after the first attempt. Each complete attempt is an episode.

## 04-Baseline — Measure random behavior

**Timing:** 5-7 min

Open [run.py](../Students/04-Baseline/run.py). Run the appropriate command above.

### What the code does

report uses 200 fresh test episodes. train(20, 7, 0) starts a zero table and learns for just 20 attempts.

### Expected output (summary)

```text
Random: 3/200 = 1.5%
20 training attempts: 0/200 = 0%
200 timeouts after training
```

### What to explain and demonstrate

Ask for a prediction before running. A tied Q-table picks Up first, which stays at the wall. Play 01-Random.mp4.

## 05-Q-Update — Learn from a reward

**Timing:** 7-9 min

Open [run.py](../Students/05-Q-Update/run.py). Run the appropriate command above.

### What the code does

A 16 x 4 table starts at zero. update changes the entry for the chosen action using the reward and best estimated future value.

### Expected output (summary)

```text
Q(14, right) = 0.20
Q(10, down) = 0.038
```

### What to explain and demonstrate

Calculate the first score as 0 + 0.2 x 1. Then calculate 0.2 x (0 + 0.95 x 0.2). The second movement earns zero now but leads toward a reward.

## 06-Train — Discover a policy

**Timing:** 9-11 min

Open [run.py](../Students/06-Train/run.py). Run the appropriate command above.

### What the code does

train(3000, 7, 0) learns via epsilon-greedy actions. report freezes learning and tests the best action per state. replay prints the route.

### Expected output (summary)

```text
First/last 100 training wins: 3 / 91
Random: 1.5%; trained: 100%
Route: 0, 1, 2, 6, 10, 14, 15
```

### What to explain and demonstrate

Show 200 successes out of 200 tests. Explain why exploratory training wins differ from greedy test wins. Play 02-Trained.mp4.

## 07-Slips — Adapt to uncertainty

**Timing:** 11-13 min

Open [run.py](../Students/07-Slips/run.py). Run the appropriate command above.

### What the code does

Two Q-tables are trained independently. With 30% slip, the actual direction may turn left or right relative to the selected action.

### Expected output (summary)

```text
Steady policy on steady ice: 100%
Steady policy on slippery ice: 44.5%
Retrained on slippery ice: 70.5%
```

### What to explain and demonstrate

The trace shows Down from 2 becoming Left to 1. Later the agent falls into tile 5. Explain stochastic transitions. Play 03-Slippery.mp4.

## 08-Experiments — Change one condition

**Timing:** 13-15 min

Open [run.py](../Students/08-Experiments/run.py). Run the appropriate command above.

### What the code does

compare trains a new Q-table and evaluates it. The first loop changes episode budget on steady ice. The second loop changes slippery conditions at 3,000 episodes.

### Expected output (summary)

```text
100 attempts: 0%; 500: 100%
1000, 3000, 5000: 100% each
0%, 30%, 50% slip: 100%, 70.5%, 44% wins
```

### What to explain and demonstrate

Ask why more attempts help early on and why higher slip can make the problem harder. Results are for seed 7 and this map.

## 09-Build — Create your own project

**Timing:** After demo

Open [run.py](../Students/09-Build/run.py). Run the appropriate command above.

### What the code does

run.py reads Prompts.txt and displays each prompt after Enter. Students use a separate empty project and their coding assistant to build lake.py in stages.

### Expected output (summary)

```text
Environment -> manual play -> baseline
-> Q-table -> training -> slippery ice
```

### What to explain and demonstrate

Paste the starter once and each numbered prompt separately. Run the generated file and check results before advancing. Allow extra time.

## 10-Review — Check understanding

**Timing:** After build

Open [run.py](../Students/10-Review/run.py). Run the appropriate command above.

### What the code does

run.py asks four questions. Press Enter to reveal each answer. Open the PDF in this folder to choose a take-home project.

### Expected output (summary)

```text
State? Current tile.
Why explore? Discover better actions.
Why many tests? Outcomes can vary.
```

### What to explain and demonstrate

Ask for an explanation before revealing answers. Assign charging dock, snack dispenser, parcel delivery or windy ridge.

## Shared functions in Reference/lake.py

| Function or constant | Purpose |
|---|---|
| MAP, MOVES, DELTAS, LIMIT | Define the grid, action order, movements and 40-move episode cap. |
| tile(), show() | Look up a tile and display the board. |
| step() | Calculate the next state, immediate reward, terminal flag and actual direction. |
| play() | Accept manual movement commands. |
| greedy() | Choose the first highest-valued action. |
| update() | Move the selected Q-value toward the learning target. |
| train() | Start a fresh Q-table and learn through repeated episodes. |
| trial(), evaluate(), report(), replay() | Test a frozen policy, count outcomes, print results and replay a path. |
| main() | Run the full comparison with --play, --episodes, --seed and --slip options. |

### Q-learning calculation

For a nonterminal transition:

```text
target = reward + 0.95 * max(Q[next_state])
Q[state][action] += 0.20 * (target - Q[state][action])
```

At a terminal transition, the target is only the immediate reward. Epsilon decreases from 1.0 to 0.05 during training. Test runs use greedy actions and frozen Q-values.

## Supporting files

- [Interactive game and prompts](../Students/Start-here.html)
- [Shared Python implementation](../Students/Reference/lake.py)
- [Student guide](../Students/Student-lab.pdf)
- [Instructor guide](Instructor.pdf)
- [Backup videos](README.md#videos)
- [Sequential coding prompts](../Students/09-Build/Prompts.txt)
- [AI coaching skill](../Students/frost-lake-coach/SKILL.md)
- [Take-home assignments](../Students/10-Review/Take-home.pdf)

The expected results use training seed 7 and 200 evaluation episodes. Training time varies by laptop. Allow about 15 minutes for the demonstration and extra time for the independent coding activity.
