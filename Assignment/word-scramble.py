import random

words = ["apple", "cherry", "banana", "grape", "orange","kiwi"]

score = 0
attempts = 6

print("Welcome to the Word Scramble Game!\n")
print("In this game, you will get +10 point for correct answer.")
print("You have only 6 attempts to guess the word\n")

while attempts > 0:

    for word in words :
       letters =list(word)
       random.shuffle(letters)
       scrambled_word = ''.join(letters)
    print("Scrambled word:", scrambled_word)
    print("Hint: First letter is", word[0])
    guess = input("Your guess: ")
    
if guess == word:
    print("you got +10 point")
    score += 10
else:
    print("Incorrect guess.")

print("Your final score is:", score)