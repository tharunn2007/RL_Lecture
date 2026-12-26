"""Optional live view of the actual Python Q-learning loop."""
import time
import lake


class LiveView:
    def __init__(self, episodes, slip):
        import tkinter as tk

        self.tk = tk
        self.root = tk.Tk()
        self.root.title("Frost Lake | Live Q-learning")
        self.root.configure(bg="#102941")
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.closed = False
        self.episodes = episodes
        self.slip = slip
        self.speed = tk.StringVar(value="Selected episodes")
        self.paused = False
        self.rate = "0.0%"
        self.recent = "0.0%"
        self.info = tk.StringVar(value="Starting from zero Q-values")
        tk.Label(self.root, text="FROST LAKE  /  LIVE TRAINING", bg="#102941",
                 fg="#a4f1e1", font=("Arial", 17, "bold")).pack(pady=12)
        self.canvas = tk.Canvas(self.root, width=440, height=440,
                                bg="#102941", highlightthickness=0)
        self.canvas.pack()
        tk.Label(self.root, textvariable=self.info, bg="#102941", fg="white",
                 font=("Arial", 12), justify="left").pack(pady=10)
        controls = tk.Frame(self.root, bg="#102941")
        controls.pack(pady=(0, 12))
        tk.OptionMenu(controls, self.speed, "Selected episodes",
                      "Every move", "Fast").pack(side="left", padx=5)
        self.pause_button = tk.Button(controls, text="Pause", command=self.toggle_pause)
        self.pause_button.pack(side="left", padx=5)
        tk.Button(controls, text="Close view", command=self.close).pack(side="left", padx=5)
        self.draw(0, [[0.0] * 4 for _ in range(16)])
        self.root.update()

    def draw(self, state, q):
        c = self.canvas
        c.delete("all")
        for tile in range(16):
            row, col = divmod(tile, 4)
            x, y = 110 * col + 5, 110 * row + 5
            cell = lake.tile(tile)
            color = {"H": "#234861", "G": "#96edd0"}.get(cell, "#bce9f9")
            c.create_rectangle(x, y, x + 100, y + 100, fill=color, outline="")
            c.create_text(x + 12, y + 13, text=str(tile), fill="#ffffff" if cell == "H" else "#102941")
            if cell in "HG":
                c.create_text(x + 50, y + 49, text="HOLE" if cell == "H" else "GOAL",
                              fill="white" if cell == "H" else "#102941", font=("Arial", 12, "bold"))
            elif max(q[tile]) > 0:
                c.create_text(x + 50, y + 78, text="↑→↓←"[lake.greedy(q, tile)],
                              fill="#087d87", font=("Arial", 22, "bold"))
                c.create_text(x + 50, y + 20, text=f"Q {max(q[tile]):.2f}", fill="#102941")
            if state == tile:
                c.create_oval(x + 29, y + 23, x + 71, y + 70, fill="#102941", outline="")
                c.create_oval(x + 37, y + 40, x + 63, y + 66, fill="white", outline="")
                c.create_oval(x + 40, y + 34, x + 46, y + 40, fill="white", outline="")
                c.create_oval(x + 54, y + 34, x + 60, y + 40, fill="white", outline="")
                c.create_polygon(x + 45, y + 43, x + 55, y + 43, x + 50, y + 49, fill="#ffb54b")

    def toggle_pause(self):
        self.paused = not self.paused
        self.pause_button.configure(text="Resume" if self.paused else "Pause")

    def close(self):
        self.closed = True
        self.root.destroy()

    def pump(self, delay=0):
        deadline = time.monotonic() + delay
        while not self.closed:
            self.root.update()
            if self.closed or (not self.paused and time.monotonic() >= deadline):
                break
            time.sleep(0.015)

    def move(self, episode, step, state, action, direction, next_state, reward, epsilon, q):
        if self.closed:
            return
        mode = self.speed.get()
        selected = episode <= 3 or episode % 250 == 0 or episode == self.episodes
        if mode == "Every move" or (mode == "Selected episodes" and selected):
            self.draw(next_state, q)
            self.info.set(
                f"Episode {episode}/{self.episodes}  |  Move {step}  |  Reward {reward}\n"
                f"Chose {lake.MOVES[action]} / moved {lake.MOVES[direction]}  |  Epsilon {epsilon:.2f}\n"
                f"Completed episodes: {self.rate} success  |  Recent 100: {self.recent}")
            self.pump(0.17 if mode == "Every move" else 0.085)

    def episode_end(self, episode, reward, rate, recent):
        if self.closed:
            return
        self.rate, self.recent = f"{rate:.1%}", f"{recent:.1%}"
        if episode % 10 == 0 or episode == self.episodes:
            self.pump()

    def finish(self, q):
        if self.closed:
            return
        result = lake.evaluate(q, self.slip)
        self.info.set(f"Training complete: {self.episodes} episodes\n"
                      f"Greedy test success: {result['goal']}/{lake.TESTS}\n"
                      "Watch the trained policy replay. Close when finished.")
        self.draw(0, q)
        self.pump(0.5)
        _, trace = lake.trial(q, 10001, self.slip)
        for _, _, _, state, _ in trace:
            if self.closed:
                return
            self.draw(state, q)
            self.pump(0.4)
        if not self.closed:
            self.root.mainloop()


def train_live(episodes, seed, slip):
    try:
        view = LiveView(episodes, slip)
    except Exception as error:
        print(f"Live window unavailable ({error}). Continuing with terminal output.")
        return lake.train(episodes, seed, slip)
    q, wins = lake.train(episodes, seed, slip, observer=view)
    view.finish(q)
    return q, wins
