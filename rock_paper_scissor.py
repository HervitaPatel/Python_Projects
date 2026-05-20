# import random


# choices = ('r','s','p')
# emojis = {'r' : '🪨' , 's' : '✂️' , 'p' : '📄'}


# while True :
#     print("Lets play! \nInstructions : \nPress r for rock, p for paper, s for scissor and enter.")
#     user_move = input("Enter your move : ").lower()

#     if user_move not in choices:
#         print("Enter a valid choice.")
#         continue

#     computer_move = random.choice(choices)

#     print(f"Your move : {emojis[user_move]}")
#     print(f"Computer move : {emojis[computer_move]}")


#     if (user_move == computer_move) :
#         print("It's a tie!")
#     elif(
#         (user_move == 'r' and computer_move == 's') or
#         (user_move == 's' and computer_move == 'p') or
#         (user_move == 'p' and computer_move == 'r')) :
#         print("You win")
#     else :
#         print("You lose!")

#     keep_playing = input("Play again? (y/n) : ").lower()
#     if keep_playing == 'n' :
#         print("Thank you for playing.")
#         break
    

import random


choices = ('r', 's', 'p')

emojis = {
    'r': '🪨',
    's': '✂️',
    'p': '📄'
}

print("Lets play!")
print("Instructions:")
print("Press r for rock, p for paper, s for scissor and enter.")


def get_user_move():
    while True:
        user_move = input("Enter your move: ").lower()

        if user_move in choices:
            return user_move
        else:
            print("Invalid choice! Try again.")


def print_choices(user_move, computer_move):
    print(f"Your move: {emojis[user_move]}")
    print(f"Computer move: {emojis[computer_move]}")


def winner(user_move, computer_move):

    if user_move == computer_move:
        print("It's a tie!")

    elif (
        (user_move == 'r' and computer_move == 's') or
        (user_move == 's' and computer_move == 'p') or
        (user_move == 'p' and computer_move == 'r')
    ):
        print("You win!")

    else:
        print("You lose!")


def play_game():

    while True:

        user_move = get_user_move()
        computer_move = random.choice(choices)

        print_choices(user_move, computer_move)
        winner(user_move, computer_move)

        keep_playing = input("Play again? (y/n): ").lower()

        if keep_playing == 'n':
            print("Thank you for playing.")
            break


play_game()