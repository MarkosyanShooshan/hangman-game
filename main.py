import random
from hangman_words import word_list
from hangman_art import stages
from hangman_art import logo

chosen_word = random.choice(word_list)
word_length = len(chosen_word)
end_of_game = False
lives = 6

print(logo)

display=[]
for _ in range(word_length):
    display+= "_"

while not end_of_game:
    guess = input("Guess a letter: ").lower().strip()

    if guess in display:
        print(f"You've already guessed {guess}")

    # chec guessed letter
    for i in range(word_length):
        letter =chosen_word[i]  
        if letter == guess:
            display[i]= letter


    # Chec if user is wrong
    if guess not in chosen_word:
        print(f"You guessed {guess},that's not in the word.You lose a life.")
        lives -= 1
        if lives ==0:
            end_of_game = True
            print("You lose.")


    # Join all the elements in the list and turn it into a String.
    print(f"{' '.join(display)}")

    # Chec if user has got all letters.
    if "_" not in display:
        end_of_game = True
        print("You win.")


    print(stages[lives])













     
    
             

            


