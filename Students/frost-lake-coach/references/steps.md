# Frost Lake - build your own agent

Start a fresh coding chat in an empty folder. Paste the starter once.
Use only the command for your operating system after each prompt.
If py -3 is unavailable on Windows, try python with Python 3.10 or later.

I am learning reinforcement learning. Keep my existing code and use only
the Python standard library. Complete just the current step. Give the run
command and one check, then wait for my result.

## 1. Build the lake

Predict • If you move up from tile 0, where do you land?

Create lake.py in this empty folder using Python 3.10+ standard library only. Work one stage at a time. Use map rows "S..H", ".H..", "...H", "H..G". Number tiles 0 to 15 row by row. S starts, . is ice, H is a hole, G is the goal. Print the board with @ on S. Print the four actions in order up, right, down, left. Explain state and action in one sentence. Stop here.

Windows  `py -3 lake.py`

macOS / Linux  `python3 lake.py`

Check • Look for four rows, @ at the top left, four holes and G at the bottom right.

## 2. Play one episode

Predict • Which two moves from the start reach tile 5?

Extend lake.py with step(state, action) returning next state, reward and done. Stay in place at edges. Give +1 only on entering G, otherwise 0. H and G end play. Add --play for w/a/s/d input with Enter, q to quit and a 40-move cap. Print state and reward after each move. Test 0 + up, 0 + right, 1 + down and 14 + right. Stop here.

Windows  `py -3 lake.py --play`

macOS / Linux  `python3 lake.py --play`

Check • Type d then s, pressing Enter each time. Expect tile 5, reward 0 and a hole. Restart and try d d s s s d.

## 3. Measure random play

Predict • How many of 200 random attempts will win?

Add a random baseline to lake.py. Start each test at 0. For seeds 10000 through 10199 use random.Random(seed + 1000000) to draw actions with randrange(4). Stop at H, G or 40 moves. Print goals, holes, timeouts and goals divided by 200 as a percentage. Keep --play. Run the default command and stop here.

Windows  `py -3 lake.py`

macOS / Linux  `python3 lake.py`

Check • The counts must sum to 200. Write down the random success rate before training.

## 4. Teach one move

Predict • A move earns +1. What happens to a score of zero?

Add a Q-table with 16 independent rows of four zeros and an update function. For H or G the target is the reward. Otherwise use reward + 0.95 * max(Q[next_state]). Move Q[state][chosen_action] 20% toward the target. In a separate test table update 14 right into the goal, then 10 down into 14. Print both changed scores and explain them. Stop before training.

Windows  `py -3 lake.py`

macOS / Linux  `python3 lake.py`

Check • Expect 0.20 then 0.038. The second move earned zero immediately. Why did its score rise?

## 5. Train and test

Predict • Should we still choose random moves in the final test?

Add --episodes (3000) and --seed (7). Start a fresh zero table. For episode i from 0 use epsilon = max(0.05, 1 - i / (0.8 * episodes)). Use one random.Random(seed) for training. If rng.random() < epsilon use rng.randrange(4), else take the first maximum. Update after each move and reset on H, G or 40 moves. Only H/G use terminal targets. Time training. Freeze Q, turn off exploration and run 200 tests. Print counts, success rate, policy arrows and a path. Stop here.

Windows  `py -3 lake.py --episodes 3000`

macOS / Linux  `python3 lake.py --episodes 3000`

Check • Compare with random play. Check that Q stays fixed during testing. Try --episodes 20 and explain the difference.

## 6. Change the ice

Predict • What if the same choice sometimes takes you sideways?

Add --slip (default 0.30). With that probability rotate the chosen direction by a random quarter turn left or right, equally likely. Skip slip draws on steady ice. Update the chosen action. Test the steady policy on slippery ice. Train a new table on slippery ice and test it too. Use separate weather RNGs seeded 10000 to 10199 for both sets of tests. Print both rates and trace chosen versus actual directions for seed 10001. Keep earlier features.

Windows  `py -3 lake.py --slip 0.30`

macOS / Linux  `python3 lake.py --slip 0.30`

Check • Record both rates. Repeat with --slip 0. Did changing the environment or training make the difference?
