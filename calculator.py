import random


def play_game():
    print("\n==============================")
    print("      NUMBER GUESSING GAME")
    print("==============================")

    # Generate a random number
    secret_number = random.randint(1, 100)

    attempts = 0

    print("I have selected a number between 1 and 100.")
    print("Try to guess it!")

    while True:
        try:
            guess = int(input("\nEnter your guess: "))

            # Check valid range
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            # Compare guess with secret number
            if guess < secret_number:
                print("Too low! Try again.")

            elif guess > secret_number:
                print("Too high! Try again.")

            else:
                print("\n🎉 Congratulations!")
                print("You guessed the correct number!")
                print("Number:", secret_number)
                print("Attempts:", attempts)
                break

        except ValueError:
            print("Please enter a valid number.")


# Main program
while True:

    play_game()

    choice = input("\nDo you want to play again? (yes/no): ")

    if choice.lower() != "yes":
        print("\nThanks for playing! 👋")
        break

print("Game ended.")