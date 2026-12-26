
import random  

words = ["apple", "mango", "python", "school", "computer"]
secret_word = random.choice(words) 

guessed_letters = []  
chances = 6           

print("Welcome to Hangman!")
print("Guess the word one letter at a time.")

while chances > 0:
    
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display = display + letter + " "
        else:
            display = display + "_ "

    print()
    print("Word:", display)

   
    if "_" not in display:
        print("Congratulations, you win! The word was", secret_word)
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
    elif guess in guessed_letters:
        print("You already guessed that letter.")
    else:
        guessed_letters.append(guess) 

        if guess in secret_word:
            print("Correct!")
        else:
            chances = chances - 1
            print("Wrong! Remaining chances:", chances)


if chances == 0:
    print()
    print("Game over, you lose! The word was", secret_word)
