import random

print("Number Guessing Game")

while True:
    num = random.randint(1, 20)
    attempts = 0
    
    while True:
        ans = int(input("Guess a number between 1 and 20: "))
        attempts = attempts + 1
        
        if ans > num:
            print("Too big, try again!")
        elif ans < num:
            print("Too small, try again!")
        elif ans == num:
            print("Correct!", attempts, "attempts")
            break
    
    choice = input("Want to play again? (yes/no): ")
    if choice == "no":
        print("Goodbye!")
        break
