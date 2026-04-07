import random 
secret_num = random.randint(1,50)

attempts = 5

print("Welcome to the Number Guessing Game!")
print("you have 5 attempts to guess the number between 1 and 50.")

while attempts > 0:
    guess = int(input("enter the number you guess: "))
    
    if guess == secret_num:
        print("You done a great job! You guessed the number correctly.")
        break
    elif guess <secret_num:
        print("It's too low! Try again.")
    elif guess >secret_num:
        print("It's too high! Try again.")
    attempts -= 1
    print("your attemopts left:", attempts)
    if attempts ==0:
        print("Secret Number was:", secret_num)
