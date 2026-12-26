# Teaching Frost Lake

[Lecture slides](../slides/Reinforcement-Learning.pptx) · [Instructor PDF](Instructor.pdf) · [Detailed walkthrough](Workshop-Report.md) · [Printable report](Workshop-Report.pdf)

## Before class

Distribute the student ZIP described in the [packaging instructions](../README.md#prepare-classroom-downloads). Open `Students/Start-here.html` locally, check [Python and Tkinter](../Students/00-Setup.md), and rehearse step 06. Choose **Fast** for a short demo. If the display fails, run with `--terminal` and use the clips below.

## 15-minute demonstration

| Time | Steps | Ask the class |
| --- | --- | --- |
| 0–5 min | 01–03 | Which action from tile 1 takes us into a hole? Can you find a safe six-move path? |
| 5–7 min | 04 | How often would a random walker reach the flag? Record predictions before running the baseline. |
| 7–9 min | 05 | Why does moving from 10 to 14 gain value when the immediate reward is zero? |
| 9–13 min | 06–07 | How do the test results change when an action can send the penguin sideways? |
| 13–15 min | 08 | Which rows compare slip probabilities at a fixed training budget? |

Use step 09 for an extended build and step 10 for review. The timing above covers the demonstration only.

## Discussion notes

- From the start, right then down reaches a hole. Right, right, down, down, down, right reaches the flag.
- In step 05, the terminal move scores 0.20. On a later visit, the update for moving down from 10 gives 0.20 × 0.95 × 0.20 = 0.038. Ask students to identify the learning rate and discount factor.
- In step 08, compare the three 3,000-episode settings. A sample run with seed 7 produced 200, 141 and 88 goals out of 200 at 0%, 30% and 50% slip. Ask students to distinguish falls from timeouts and explain why one seed gives limited evidence.

**Exit ticket** — Have each student name a state and an action, explain the positive update at tile 10, and support one claim with two comparable rows from the [student table](../Students/README.md#record-your-evidence).

## Videos

[Random policy](../Students/04-Baseline/01-Random.mp4) · [Trained policy](../Students/06-Train/02-Trained.mp4) · [Slippery ice](../Students/07-Slips/03-Slippery.mp4)
