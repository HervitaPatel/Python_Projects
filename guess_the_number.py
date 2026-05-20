# import random

# num = random.randint(1,100)
# print("Guess a number between 1 to 100. Zeros/Characters/Symbols are not allowed.")

# while True :

#     user_guess = input("Enter the number: ")

#     if not user_guess.isdigit():
#         print("Invalid entry! Enter numbers only.")
#         continue

#     user_guess = int(user_guess)
    
#     if num == user_guess :
#         print("Congratulations, You guessed the correct number!")
#         break

#     elif num > user_guess :
#         print("Guess a Higher number.")

#     else :
#         print("Guess a Lower number.")




import random

num = random.randint(1,100)
print("Guess a number between 1 to 100. Zeros/Characters/Symbols are not allowed.")

while True :

    try:

        user_guess = int(input("Enter the number: "))


        if num == user_guess :
            print("Congratulations, You guessed the correct number!")
            break

        elif num > user_guess :
            print("Guess a Higher number.")

        else :
            print("Guess a Lower number.")

    except ValueError :
        print("Invalid entry!")
