import random
words = {
    "python": "A popular programming language",
    "apple": "A fruit",
    "tiger": "A wild animal",
    "computer": "An electronic device",
    "flower": "A beautiful part of a plant"
}
word = random.choice(list(words.keys()))
hint = words[word]
guessed_letters = []
attempts = 6
print("===== WELCOME TO HANGMAN GAME =====")
print("Guess the hidden word!")
print("Type 'hint' to get a clue.")
while attempts > 0:
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    print("\nWord:", display)
    print("Attempts left:", attempts)
    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        break
    guess = input("Enter a letter: ").lower()
    if guess == "hint":
        print("Hint:", hint)
        continue
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue
    guessed_letters.append(guess)
    if guess in word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        attempts -= 1
if attempts == 0:
    print("\nGAME OVER!")
    print("The correct word was:", word)
