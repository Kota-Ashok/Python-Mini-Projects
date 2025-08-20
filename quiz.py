# quiz.py
questions = [
    {"q": "What is the capital of France?", "a": "Paris"},
    {"q": "What is 5 + 7?", "a": "12"},
    {"q": "What is the largest planet?", "a": "Jupiter"}
]

score = 0

print("--- Quiz Game ---")
for q in questions:
    answer = input(q["q"] + " ").strip()
    if answer.lower() == q["a"].lower():
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer is {q['a']}.")

print(f"Your score: {score}/{len(questions)}")
