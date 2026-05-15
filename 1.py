# Simple Guess the Number Game using Tkinter

import tkinter as tk
import random

# Generate random number
secret_number = random.randint(1, 10)

# Function to check answer
def check_guess():
    guess = int(entry.get())

    if guess == secret_number:
        result_label.config(text="🎉 Correct! You Won!")
    elif guess < secret_number:
        result_label.config(text="Too Low! Try Again.")
    else:
        result_label.config(text="Too High! Try Again.")

# Create window
root = tk.Tk()
root.title("Guess The Number Game")
root.geometry("400x250")

# Heading
heading = tk.Label(root, text="Guess a Number Between 1 and 10",
                   font=("Arial", 14))
heading.pack(pady=20)

# Entry box
entry = tk.Entry(root, font=("Arial", 14))
entry.pack(pady=10)

# Button
check_button = tk.Button(root, text="Check",
                         font=("Arial", 12),
                         command=check_guess)
check_button.pack(pady=10)

# Result label
result_label = tk.Label(root, text="",
                        font=("Arial", 13))
result_label.pack(pady=20)

# Run window
root.mainloop()