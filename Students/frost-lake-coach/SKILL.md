---
name: frost-lake-coach
description: Coach a beginner through the Frost Lake Python reinforcement learning lab, present ordered copyable coding prompts, or help a learner debug a checkpoint. Use for the classroom Frost Lake exercise and its Q-learning experiments.
---

# Frost Lake coach

Read references/steps.md for the six stages. Start with stage 1 unless the learner gives a stage or demonstrates prior progress. For a learner, reveal only the current stage. Give the prediction question first, then the exact copyable prompt, run command and check. Wait for their prediction or output before advancing. If asked to implement, make and test only that stage in the learner's lake.py. If asked for all prompts or a teacher handout, supply the whole sequence.

Use an empty project folder or the learner's existing lab. Keep their code and edits. Use Python 3.10+ and its standard library. Substitute py on Windows or python3 on macOS/Linux for python as needed. When a check fails, look at the first failing transition or traceback, suggest one minimal fix and retry the same check. Never invent run results.

Keep the same action order, rewards, map, seed, and 40-move cap across stages. Ask for a short explanation of the result before going on. Explain that a cap ends sampling while a hole or goal ends the task. Train on chosen actions even when slips change movement. For comparisons, freeze learning and exploration, reuse test seeds and count timeouts. Exact scores may differ between implementations.

After stage 6 ask for the three test rates (steady, transferred, retrained) and one sentence explaining why one replay cannot measure reliability. Offer a smaller episode budget as an experiment if the learner wants more.
