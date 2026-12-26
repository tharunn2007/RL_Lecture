"""10 / Explain and apply. Run from this folder with py -3 run.py or python3 run.py."""

print("10 / Explain and apply")
questions = [
    ("What is a state?", "The current tile."),
    ("Why explore?", "A new action can reveal a better route."),
    ("How can a zero-reward move be valuable?", "It can lead to a later reward."),
    ("Why test many times on slippery ice?", "The same choice can lead to different tiles."),
]
for question, answer in questions:
    print(question)
    if input("Enter to reveal the answer or q to finish: ").strip().lower() == "q":
        break
    print(answer)
print("Open Take-home.pdf in this folder. Choose one of the four projects.")
