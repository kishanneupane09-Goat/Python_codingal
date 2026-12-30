import random
secret = random.randint(1, 100) 
attempts=0 
print("I'm thinking of a number between 1 and 100. can you guess what it is?")
while True:
    guess = int(input("Enter your guess: "))
    attempts += 1
    if guess < secret:
        print("Too low! Try again.")
    elif guess > secret:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You've guessed the number {secret} in {attempts} attempts.")
        break   