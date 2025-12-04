import random

words = ["python", "java", "kotlin", "javascript", "ruby", "swift"]

# Randomly choose a word
chosen_word = random.choice(words)
word_display = ['_' for _ in chosen_word]
attempts = 8
guessed_letters = set()  # Pour éviter de répéter la même lettre

print("Welcome to Hangman!")

while attempts > 0 and '_' in word_display:
    print("\nWord:", ' '.join(word_display))
    print("Attempts left:", attempts)
    print("Guessed letters:", ", ".join(sorted(guessed_letters)) if guessed_letters else "None")

    guess = input("\nGuess a letter: ").lower().strip()

    # 1️⃣ Vérifier l'entrée
    if len(guess) != 1:
        print("Please enter ONLY one letter.")
        continue
    if not guess.isalpha():
        print("Letters only please.")
        continue

    # 2️⃣ Vérifier si déjà devinée
    if guess in guessed_letters:
        print(f"You already tried '{guess}'.")
        continue

    guessed_letters.add(guess)

    # 3️⃣ Vérifier si lettre correcte
    if guess in chosen_word:
        print("Good job! Letter found 🎉")
        for index, letter in enumerate(chosen_word):
            if letter == guess:
                word_display[index] = guess
    else:
        print("That letter doesn't appear in the word.")
        attempts -= 1

# 4️⃣ Fin du jeu
print("\n=========================")
if '_' not in word_display:
    print("🎉 You guessed the word!")
    print("Word:", ''.join(word_display))
    print("You survived! 😄")
else:
    print("💀 You ran out of attempts.")
    print("The word was:", chosen_word)
    print("You lost!")
print("=========================")
