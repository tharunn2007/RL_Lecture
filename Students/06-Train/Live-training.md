## Live training (folders 06 and 07)

Open the run.py file and use Run Without Debugging (Ctrl+F5) in VS Code, or run it in a terminal. A live graphical window displays the penguin, current episode, actual direction, reward, epsilon, success rates and learned Q-values. The terminal prints a numerical line for every episode.

- Selected episodes (default): animates the first three, every 250th and the final episode. All 3,000 episodes are trained.
- Every move: animates all transitions; the full run takes much longer.
- Fast: runs without animation during training, then shows the learned replay.
- Pause / Resume: pause the live training display.
- Close view: continue training in the terminal. At completion close the window to see the final terminal report.

The live window uses Python's Tkinter module. Check it with `python3 -m tkinter` on Linux/macOS or `py -3 -m tkinter` on Windows. Standard Python installations often include Tkinter. On Ubuntu/Debian install `python3-tk` if needed; on Fedora install `python3-tkinter`. On macOS or Windows use a Python installer with Tk support. If no graphical window is available, the numerical training proceeds automatically. You can also pass `--terminal` to run.py in folders 06 and 07.


For Linux, follow your distribution-specific package manager instructions in [00-Setup.md](../00-Setup.md).
