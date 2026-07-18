import random
word_list = ["python", "computer", "keyboard", "monitor", "programming"]
secret_word = random.choice(word_list)
guessed_letters = []
attempts = 6

print("*" * 20 )
print(" HANGMAN WORD GAME!")
print("*" * 20)

while attempts > 0:

    current_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            current_word += letter + " "
        else:
            current_word += "_ "

    print("\n ------------------------")
    print("Word to Guess :", current_word)
    print("Guessed Letters :", " ".join(guessed_letters) if guessed_letters else "None")
    print("Attempts Left :", attempts)
    print("\n -------------------------")
    if "_" not in current_word:
        print("\n🎉 Congratulations! YOU WIN ")
        print("The secret word is:", secret_word.upper())
        break

    guess = input("Enter your guess: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter only one alphabet.")
        continue

    if guess in guessed_letters:
        print("⚠ You already entered", guess)
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("✅ Correct Guess!")
    else:
        attempts -= 1
        print("❌ Incorrect Guess!")

if attempts == 0:
    print("\n================================")
    print("GAME OVER")
    print("The correct word was:", secret_word.upper())
    print("Better Luck Next Time!")
    print("================================")