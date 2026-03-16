def calculate_score(score, total):
    percentage = (score / total) * 100
    print(f"\nYour final score is {score} out of {total} ({percentage:.2f}%).")
    if percentage >= 50:
        print("Congratulations! You passed the quiz.")
    else:
        print("You failed the quiz. Better luck next time!")

def run_quiz():
    # 1. Setup: List of dictionaries with question, options, and correct answer
    quiz = [
        {
            "question": "What is the capital of France?",
            "options": ["a) Paris", "b) London", "c) Berlin", "d) Madrid"],
            "correct_answer": "a"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["a) Earth", "b) Mars", "c) Jupiter", "d) Venus"],
            "correct_answer": "b"
        },
        {
            "question": "What is the largest ocean on Earth?",
            "options": ["a) Atlantic", "b) Indian", "c) Pacific", "d) Arctic"],
            "correct_answer": "c"
        }
    ]

    score = 0
    total_questions = len(quiz)

    # 2. Execute: Loop through the quiz list
    for item in quiz:
        print("\n" + item["question"])
        for option in item["options"]:
            print(option)

        # 3. Interact: Get user input
        answer = input("Enter your answer (a/b/c/d): ").lower().strip()

        # 4. Evaluate: Check if answer is correct
        if answer == item["correct_answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer was '{item['correct_answer']}'.")

    # 5. Output: Calculate and print final score and pass/fail message
    calculate_score(score, total_questions)

if __name__ == "__main__":
    run_quiz()