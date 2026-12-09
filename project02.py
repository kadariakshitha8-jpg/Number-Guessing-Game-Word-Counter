
import random

# NUMBER GUESSING GAME
def number_guessing_game():

    print("\nWelcome to Number Guessing Game!")

    number = random.randint(1, 100)
    attempts = 0
    score = 100

    while True:
        guess = int(input("Guess a number (1-100): "))
        attempts += 1

        if guess == number:
            print("Congratulations! You won!")
            print("Attempts:", attempts)
            print("Score:", max(score - (attempts - 1) * 10, 0))
            break

        elif guess < number:
            print("Too low! Try again.")

        else:
            print("Too high! Try again.")


# WORD COUNTER
def word_counter():

    filename = input("Enter file name: ")

    try:
        with open(filename, "r") as file:
            text = file.read()

        words = text.lower().split()
        frequency = {}

        for word in words:
            word = word.strip(".,!?")

            if word:
                frequency[word] = frequency.get(word, 0) + 1

        print("Total words:", sum(frequency.values()))

        print("\nWord Frequency:")

        for word, count in frequency.items():
            print(word, ":", count)

    except FileNotFoundError:
        print("File not found!")


# MAIN MENU
while True:

    print("\n===== PROJECT 02 =====")
    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        number_guessing_game()

    elif choice == "2":
        word_counter()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
