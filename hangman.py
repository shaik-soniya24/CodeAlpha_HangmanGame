
import random
import os

class HangmanGame:
    def __init__(self):
        self.levels = {
            "easy": ["cat", "dog", "sun"],
            "medium": ["python", "robot", "laptop"],
            "hard": ["algorithm", "developer", "framework"]
        }

        self.hints = {
            "cat": "Pet animal",
            "dog": "Man's best friend",
            "sun": "A star",
            "python": "Programming language",
            "robot": "A machine",
            "laptop": "Portable computer",
            "algorithm": "Problem-solving steps",
            "developer": "Writes code",
            "framework": "Used for building apps"
        }

        self.hangman_stages = [
            """
               -----
               |   |
                   |
                   |
                   |
                   |
            """,
            """
               -----
               |   |
               O   |
                   |
                   |
                   |
            """,
            """
               -----
               |   |
               O   |
               |   |
                   |
                   |
            """,
            """
               -----
               |   |
               O   |
              /|   |
                   |
                   |
            """,
            """
               -----
               |   |
               O   |
              /|\\  |
                   |
                   |
            """,
            """
               -----
               |   |
               O   |
              /|\\  |
              /    |
                   |
            """,
            """
               -----
               |   |
               O   |
              /|\\  |
              / \\  |
                   |
            """
        ]

        self.word = ""
        self.guessed_letters = set()
        self.wrong_attempts = 0
        self.max_attempts = 6
        self.score = 0
        self.hint_used = False

    # ---------------- Difficulty ----------------
    def choose_difficulty(self):
        print("\n🎮 Choose Difficulty")
        print("1. Easy  2. Medium  3. Hard")

        while True:
            choice = input("Enter choice: ")

            if choice == "1":
                level = "easy"
                break
            elif choice == "2":
                level = "medium"
                break
            elif choice == "3":
                level = "hard"
                break
            else:
                print("⚠️ Invalid choice")

        self.word = random.choice(self.levels[level])
        print(f"\n✔ Level Selected: {level.upper()}")

    # ---------------- Display Word ----------------
    def display_word(self):
        return " ".join(
            letter if letter in self.guessed_letters else "_"
            for letter in self.word
        )

    # ---------------- Hint ----------------
    def show_hint(self):
        if not self.hint_used:
            print(f"\n💡 Hint: {self.hints.get(self.word, 'No hint')}")
            self.hint_used = True
        else:
            print("⚠️ Hint already used")

    # ---------------- Save Score ----------------
    def save_score(self):
        with open("scores.txt", "a") as f:
            f.write(f"{self.score} | {self.word}\n")

    # ---------------- Leaderboard ----------------
    def show_leaderboard(self):
        if not os.path.exists("scores.txt"):
            print("No leaderboard yet.")
            return

        print("\n🏆 LEADERBOARD (Top Scores)")
        with open("scores.txt", "r") as f:
            scores = f.readlines()

        scores = [line.strip() for line in scores]
        scores.sort(reverse=True)

        for i, s in enumerate(scores[:5], 1):
            print(f"{i}. {s}")

    # ---------------- Game ----------------
    def play_game(self):

        self.guessed_letters = set()
        self.wrong_attempts = 0
        self.hint_used = False

        self.choose_difficulty()

        print("\n🎮 GAME STARTED")
        print("Type 'hint' for clue (once)")
        print(f"You have {self.max_attempts} wrong attempts\n")

        while self.wrong_attempts < self.max_attempts:

            print(self.hangman_stages[self.wrong_attempts])
            print("Word:", self.display_word())
            print("Score:", self.score)

            if "_" not in self.display_word():
                print("\n🎉 YOU WON!")
                self.score += 10
                self.save_score()
                return

            guess = input("Enter letter: ").lower()

            if guess == "hint":
                self.show_hint()
                continue

            if len(guess) != 1 or not guess.isalpha():
                print("⚠️ Invalid input")
                continue

            if guess in self.guessed_letters:
                print("⚠️ Already guessed")
                continue

            self.guessed_letters.add(guess)

            if guess in self.word:
                print("✅ Correct\n")
            else:
                self.wrong_attempts += 1
                print("❌ Wrong\n")

        print(self.hangman_stages[-1])
        print("\n💀 GAME OVER! Word:", self.word)
        self.save_score()

    # ---------------- Start ----------------
    def start(self):
        while True:
            self.play_game()

            again = input("\nPlay again? (y/n): ").lower()
            if again != "y":
                print("\n👋 Final Score:", self.score)
                self.show_leaderboard()
                break


if __name__ == "__main__":
    game = HangmanGame()
    game.start()