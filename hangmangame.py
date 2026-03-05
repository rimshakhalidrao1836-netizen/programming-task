import random

# predefined words list
words = ["apple", "tiger", "table", "chair", "plant"]

# choose random word
word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("Welcome to Hangman Game!")

while wrong_guesses < max_wrong:
    
    display_word = ""
    
    for letter in word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"
    
    print("Word:", display_word)
    
    if display_word == word:
        print("Congratulations! You guessed the word.")
        break
    
    guess = input("Enter a letter: ")
    
    if guess in guessed_letters:
        print("You already guessed this letter.")
    
    elif guess in word:
        print("Correct guess!")
        guessed_letters.append(guess)
    
    else:
        print("Wrong guess!")
        guessed_letters.append(guess)
        wrong_guesses += 1
        print("Wrong attempts:", wrong_guesses)

if wrong_guesses == max_wrong:
    print("Game Over! The word was:", word)