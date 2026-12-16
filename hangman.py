import random
words = ["python","computer","apple","class","program"]
word = random.choice(words)
guessed_letters = []
attempts = 6
while attempts > 0:
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display +="_ "
    print("\nword:", display)
    print("Remaining attempts:", attempts)
    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You Won!")
        break
    guess = input("Guess a leter: ").lower()    
    if len(guess) != 1 or not guess.isalpha():
        print("please enter a sinle letter.")
        continue
    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        attempts -= 1
else:
    print("\nYou lost!")
    print("The correct word was:", word)              
