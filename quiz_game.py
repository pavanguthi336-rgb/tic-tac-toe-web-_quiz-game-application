# quiz_game.py

class Question:
    def _init_(self, question, options, correct_answers, qtype="single"):
        self.question = question
        self.options = options
        self.correct_answers = correct_answers  # List of correct answers (index-based)
        self.qtype = qtype

    def ask(self):
        print("\n" + self.question)
        for i, option in enumerate(self.options):
            print(f"{i + 1}. {option}")

        if self.qtype == "multi":
            answer = input("Select one or more options (comma separated): ")
            try:
                answers = [int(a.strip()) - 1 for a in answer.split(",")]
            except:
                print("Invalid input.")
                return False
            return set(answers) == set(self.correct_answers)

        elif self.qtype == "fill":
            answer = input("Your answer: ").strip().lower()
            return answer == self.correct_answers[0].lower()

        else:  # single choice
            answer = input("Select the correct option (1-4): ")
            try:
                return int(answer) - 1 == self.correct_answers[0]
            except:
                print("Invalid input.")
                return False


def run_quiz():
    questions = [
        Question(
            "What is the capital of France?",
            ["Berlin", "Madrid", "Paris", "Rome"],
            [2]
        ),
        Question(
            "Which of the following are programming languages?",
            ["Python", "HTML", "C++", "HTTP"],
            [0, 2],
            "multi"
        ),
        Question(
            "Fill in the blank: The Earth revolves around the ____.",
            [],
            ["Su]()
