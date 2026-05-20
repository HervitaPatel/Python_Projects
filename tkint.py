import tkinter as tk
import random

# ------------------- GAME DATA -------------------

choices = ('r', 'p', 's')

emojis = {
    'r': '🪨',
    'p': '📄',
    's': '✂️'
}

# ------------------- MAIN WINDOW -------------------

root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x500")
root.config(bg="#2c2c2c")
# ------------------- SCORES -------------------

user_score = 0
computer_score = 0

# ------------------- FUNCTIONS -------------------

def play(user_move):

    global user_score, computer_score

    computer_move = random.choice(choices)

    # Show choices
    user_choice_label.config(
        text=f"You: {emojis[user_move]}"
    )

    computer_choice_label.config(
        text=f"Computer: {emojis[computer_move]}"
    )

    # Decide winner
    if user_move == computer_move:
        result = "It's a Tie!"

    elif (
        (user_move == 'r' and computer_move == 's') or
        (user_move == 's' and computer_move == 'p') or
        (user_move == 'p' and computer_move == 'r')
    ):
        result = "You Win! 🎉"
        user_score += 1

    else:
        result = "You Lose! 😢"
        computer_score += 1

    # Update labels
    result_label.config(text=result)

    score_label.config(
        text=f"Score\nYou: {user_score}  |  Computer: {computer_score}"
    )


def reset_game():

    global user_score, computer_score

    user_score = 0
    computer_score = 0

    user_choice_label.config(text="You: ")
    computer_choice_label.config(text="Computer: ")
    result_label.config(text="Make your move!")

    score_label.config(
        text="Score\nYou: 0  |  Computer: 0"
    )

# ------------------- UI ELEMENTS -------------------

title_label = tk.Label(
    root,
    text="Rock Paper Scissors",
    font=("Arial", 24, "bold"),
    bg="#2c2c2c"
    )

title_label.pack(pady=20)

result_label = tk.Label(
    root,
    text="Make your move!",
    font=("Arial", 18),
    bg="#2c2c2c"
    )

result_label.pack(pady=10)

user_choice_label = tk.Label(
    root,
    text="You: ",
    font=("Arial", 22),
    bg="#2c2c2c")

user_choice_label.pack(pady=10)

computer_choice_label = tk.Label(
    root,
    text="Computer: ",
    font=("Arial", 22),
    bg="#2c2c2c")

computer_choice_label.pack(pady=10)

score_label = tk.Label(
    root,
    text="Score\nYou: 0  |  Computer: 0",
    font=("Arial", 16),
    bg="#2c2c2c"
)

score_label.pack(pady=20)

# ------------------- BUTTONS -------------------

button_frame = tk.Frame(root, bg="#2c2c2c")
button_frame.pack(pady=20)

rock_button = tk.Button(
    button_frame,
    text="🪨 Rock",
    font=("Arial", 14),
    width=10,
    command=lambda: play('r')
)

rock_button.grid(row=0, column=0, padx=10)

paper_button = tk.Button(
    button_frame,
    text="📄 Paper",
    font=("Arial", 14),
    width=10,
    command=lambda: play('p')
)

paper_button.grid(row=0, column=1, padx=10)

scissor_button = tk.Button(
    button_frame,
    text="✂️ Scissor",
    font=("Arial", 14),
    width=10,
    command=lambda: play('s')
)

scissor_button.grid(row=0, column=2, padx=10)

# Reset Button
reset_button = tk.Button(
    root,
    text="Reset Game",
    font=("Arial", 14),
    bg="orange",
    command=reset_game
)

reset_button.pack(pady=20)

# ------------------- RUN WINDOW -------------------

root.mainloop()