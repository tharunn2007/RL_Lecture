# Reinforcement Learning · Frost Lake

Can a penguin learn to reach a flag when the ice sometimes sends it in the wrong direction?

Play a 4 × 4 grid world, measure a random policy, then train a Q-learning agent. Compare its performance on steady and slippery ice over 200 test episodes per setting.

**[Student lab](Students/README.md) · [Teacher guide](Teachers/README.md) · [PowerPoint lecture](slides/Reinforcement-Learning.pptx) · [Take-home exercises](Students/10-Review/Take-home.pdf)**

## Start here

Download **Code → Download ZIP** and extract it, or clone the repository. Open [Students/Start-here.html](Students/Start-here.html) locally in a browser to play. GitHub displays the HTML source.

For the coding lab, use Python 3.10 or newer. All exercises use the standard library. Run these commands from the repository root. On Windows, replace `python3` with `py -3`.

```bash
python3 Students/01-Lake/run.py
python3 Students/03-Play/run.py
python3 Students/04-Baseline/run.py
python3 Students/06-Train/run.py --terminal
```

Remove `--terminal` to watch training with Tkinter. See the [installation guide](Students/00-Setup.md) and [all ten activities](Students/README.md).

## Lecture map

Download the [88-slide PowerPoint](slides/Reinforcement-Learning.pptx) using GitHub’s download button. The lab uses a table of 64 action values. Slides 57–58 introduce the update used in step 05.

| Slides | Topic | Classroom connection |
| --- | --- | --- |
| 1–10 | Motivation and prerequisites | Ask how a computer could discover a safe path. |
| 11–29 | Neural networks, optimization and generalization | Discuss what a model learns from feedback. |
| 30–49 | Markov decision processes, returns and Monte Carlo methods | Identify states and actions in steps 01–04. |
| 50–62 | Temporal difference learning, SARSA and Q-learning | Work through steps 05–08. |
| 63–76 | Deep Q-networks, policy gradients and actor-critic methods | Ask what happens when the table becomes too large. |
| 77–88 | Reward prediction, world models, imitation and recap | Discuss how a demonstration might help the penguin. |

## Prepare classroom downloads

After committing changes, run the following from the repository root in Bash.

```bash
bash scripts/package.sh
```

The script exports the latest commit into `dist/`. Share **Frost-Lake-Students.zip** for the lab alone or **Frost-Lake-Workshop.zip** for the entire repository including slides and teaching notes. **frost-lake-coach.zip** contains the optional coaching skill. Anyone with repository access can read the teacher materials.
