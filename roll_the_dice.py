import random

counter = 0

while True:
    dice_roll = input("Do you want to roll the dice? : y/n : ").lower()
    if dice_roll == 'y' :
        dice_num1 = random.randint(1,6)
        dice_num2 = random.randint(1,6)

        counter += 1

        print(f"You rolled : {dice_num1,dice_num2}")
    elif dice_roll == 'n':
        print(f"Thank you for playing! You rolled the dice {counter} times")
        break
    else :
        print("Invalid input. Try again!")







# import random


# dice_roll = int(input("How many times you want to roll the dice? : "))

# for i in range(dice_roll) :
#         dice_num1 = random.randint(1,6)
#         dice_num2 = random.randint(1,6)
#         print(f"You rolled : {i+1} = {dice_num1 , dice_num2}")
    
