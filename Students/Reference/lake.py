"""Frost Lake. Run python lake.py to compare policies, or add --play to walk."""
import argparse
import random
import time

MAP = ("S..H", ".H..", "...H", "H..G")
MOVES = ("up", "right", "down", "left")
DELTAS = ((-1, 0), (0, 1), (1, 0), (0, -1))
LIMIT = 40
ALPHA = 0.2
GAMMA = 0.95
TESTS = 200


def tile(state):
    return MAP[state // 4][state % 4]


def show(state):
    for row in range(4):
        print(" ".join("@" if state == 4 * row + col else MAP[row][col]
                       for col in range(4)))


def step(state, action, slip, rng):
    """Return the next state, reward, terminal flag and actual direction."""
    direction = action
    if slip and rng.random() < slip:
        direction = (action + rng.choice([-1, 1])) % 4
    row, col = divmod(state, 4)
    dr, dc = DELTAS[direction]
    row = min(3, max(0, row + dr))
    col = min(3, max(0, col + dc))
    new_state = 4 * row + col
    cell = tile(new_state)
    return new_state, int(cell == "G"), cell in "HG", direction


def play():
    print("@ = you, H = hole, G = goal. Use w/a/s/d, then Enter. q quits.")
    state = 0
    keys = ["w", "d", "s", "a"]
    rng = random.Random(7)
    show(state)
    for _ in range(LIMIT):
        key = input("Move? ").strip().lower()
        while key not in keys + ["q"]:
            key = input("Use w/a/s/d or q. ").strip().lower()
        if key == "q":
            return
        state, reward, done, _ = step(state, keys.index(key), 0, rng)
        show(state)
        print("State", state, "  Reward", reward)
        if done:
            print("Goal!" if reward else "Hole!")
            return
    print("Time limit reached.")


def greedy(q, state):
    values = q[state]
    return values.index(max(values))  # Break evaluation ties in move order.


def update(q, state, action, reward, new_state, done):
    target = reward
    if not done:
        target += GAMMA * max(q[new_state])
    q[state][action] += ALPHA * (target - q[state][action])


def train(episodes, seed, slip, observer=None, verbose=True):
    rng = random.Random(seed)
    q = [[0.0] * 4 for _ in range(16)]
    wins = []
    total_wins = 0
    if verbose:
        print(f"Training: {episodes} episodes, slip={slip:.0%}", flush=True)
    for episode in range(episodes):
        state = 0
        epsilon = max(0.05, 1 - episode / (0.8 * episodes))
        for move in range(LIMIT):
            if rng.random() < epsilon:
                action = rng.randrange(4)
            else:
                action = greedy(q, state)
            new_state, reward, done, direction = step(state, action, slip, rng)
            # A time cap just cuts sampling short. Only H/G are terminal.
            update(q, state, action, reward, new_state, done)
            if observer is not None:
                observer.move(episode + 1, move + 1, state, action, direction, new_state, reward, epsilon, q)
            state = new_state
            if done:
                break
        wins.append(reward)
        total_wins += reward
        rate = total_wins / (episode + 1)
        if verbose:
            print(f"Episode {episode + 1:4}/{episodes} | Reward {reward} | Epsilon {epsilon:.3f} | Success {rate:.2%}", flush=True)
        if observer is not None:
            observer.episode_end(episode + 1, reward, rate, sum(wins[-100:]) / len(wins[-100:]))
    return q, wins


def trial(q, seed, slip):
    """Run one test with independent action and weather random streams."""
    actions = random.Random(seed + 1000000)
    weather = random.Random(seed)
    state = 0
    trace = []
    for _ in range(LIMIT):
        action = actions.randrange(4) if q is None else greedy(q, state)
        new_state, reward, done, direction = step(state, action, slip, weather)
        trace.append((state, action, direction, new_state, reward))
        state = new_state
        if done:
            return ("goal" if reward else "hole"), trace
    return "timeout", trace


def evaluate(q, slip):
    counts = dict(goal=0, hole=0, timeout=0)
    for seed in range(10000, 10000 + TESTS):
        outcome, _ = trial(q, seed, slip)
        counts[outcome] += 1
    return counts


def report(label, q, slip):
    counts = evaluate(q, slip)
    rate = counts["goal"] / TESTS
    print(f"{label:23} {rate:6.1%}  {counts}")


def replay(q, seed, slip):
    result, trace = trial(q, seed, slip)
    for state, action, direction, new_state, reward in trace:
        print(f"{state:2}  chose {MOVES[action]:5}  moved {MOVES[direction]:5}"
              f"  -> {new_state:2}  reward {reward}")
    print(result.upper())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--play", action="store_true")
    parser.add_argument("--episodes", type=int, default=3000)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--slip", type=float, default=0.30)
    args = parser.parse_args()
    if args.episodes < 1 or not 0 <= args.slip <= 1:
        parser.error("Use positive episodes and slip between 0 and 1.")
    if args.play:
        play()
        return

    print("FROST LAKE   S start   . ice   H hole   G goal   @ agent")
    show(0)
    print(f"Training episodes per table = {args.episodes}, seed = {args.seed}")
    start = time.perf_counter()
    dry, wins = train(args.episodes, args.seed, 0)
    icy, _ = train(args.episodes, args.seed, args.slip)
    print(f"Training time for both tables = {time.perf_counter() - start:.3f} s")
    window = min(100, args.episodes)
    print(f"Steady ice training wins in first and last {window} attempts:",
          sum(wins[:window]), sum(wins[-window:]))
    print(f"\nFresh tests per row = {TESTS}. Slip chance = {args.slip:.0%}")
    report("Random / steady", None, 0)
    report("Trained / steady", dry, 0)
    report("Random / slippery", None, args.slip)
    report("Steady policy / slips", dry, args.slip)
    report("Retrained / slips", icy, args.slip)
    print("\nSteady policy     Q at start")
    for row in range(4):
        symbols = []
        for state in range(4 * row, 4 * row + 4):
            symbol = tile(state)
            if symbol not in "HG":
                symbol = "^>v<"[greedy(dry, state)]
            symbols.append(symbol)
        print(" ".join(symbols), f"          {MOVES[row]:5} {dry[0][row]:.3f}")
    print("\nSteady test")
    replay(dry, 10001, 0)
    print("\nSame policy with slips")
    replay(dry, 10001, args.slip)


if __name__ == "__main__":
    main()
