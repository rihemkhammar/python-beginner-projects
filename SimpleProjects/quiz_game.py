questions = [
    {
        "prompt": "What is the capital of France?",
        "options": ["A. Paris", "B. London", "C. Berlin", "D. Madrid"],
        "answer": "A"
    },
    {
        "prompt": "Which language is primarily spoken in Brazil?",
        "options": ["A. Spanish", "B. Portuguese", "C. English", "D. French"],
        "answer": "B"
    },
    {
        "prompt": "What is the smallest prime number?",
        "options": ["A. 1", "B. 2", "C. 3", "D. 5"],
        "answer": "B"
    },
    {
        "prompt": "Who wrote 'To Kill a Mockingbird'?",
        "options": ["A. Harper Lee", "B. Mark Twain", "C. J.K. Rowling", "D. Ernest Hemingway"],
        "answer": "A"
    }
]

def run_quiz(questions):
    score = 0
    for question in questions:
        print("\n" + question['prompt'])
        for option in question["options"]:
            print(option)
        answer = input("Enter your answer (A, B, C, or D): ").strip().upper()
        if answer == question["answer"]:
            print("Correct! 🎉")
            score += 1
        else:
            print(f"Wrong 😢! The correct answer is {question['answer']}.\n")
    print(f"\nYou got {score} out of {len(questions)} questions correct.")
    if score == len(questions):
        print("Excellent! You got all answers right! 🏆")
    elif score >= len(questions)//2:
        print("Good job! 👍")
    else:
        print("Better luck next time! 💪")

# Lancer le quiz
if __name__ == "__main__":
    run_quiz(questions)
