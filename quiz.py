import json

# Load questions from JSON file
with open("ques.json", "r") as file:
    questions = json.load(file)

score = 0

print("\n===== Welcome to the Python Quiz Game =====\n")

for i, q in enumerate(questions, start=1):
    print(f"Q{i}: {q['question']}")
    for option in q["options"]:
        print(option)

    answer = input("Your answer (A/B/C/D): ").strip().upper()

    if answer == q["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! Correct answer: {q['answer']}\n")

total_questions = len(questions)
percentage = (score / total_questions) * 100

print("===== Quiz Over =====")
print(f"Your final score: {score}/{total_questions}")
print(f"Percentage: {percentage:.2f}%\n")

if percentage >= 70:
    print("🎉 Great job!")
else:
    print("📚 Keep practicing!")
