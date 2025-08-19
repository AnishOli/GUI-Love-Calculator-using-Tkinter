import tkinter as tk
import random

def love_calculator(name1, name2):
    n1 = name1.strip().lower()
    n2 = name2.strip().lower()

    seed = sum(ord(c) for c in (n1 + n2))
    random.seed(seed)

    percentage = random.randint(50, 100)

    if percentage > 85:
        message = "Perfect match! ❤️"
    elif percentage > 65:
        message = "Pretty good together 💕"
    else:
        message = "Could work, but needs effort 💛"

    return f"{name1} + {name2} = {percentage}%\n{message}"


def calculate():
    name1 = entry1.get()
    name2 = entry2.get()

    if not name1 or not name2:
        result_label.config(text="Please enter both names!")
    else:
        result = love_calculator(name1, name2)
        result_label.config(text=result)


# Tkinter GUI setup
root = tk.Tk()
root.title("Love Calculator 💖")
root.geometry("400x300")

tk.Label(root, text="Enter First Name:").pack(pady=5)
entry1 = tk.Entry(root, font=("Arial", 12))
entry1.pack(pady=5)

tk.Label(root, text="Enter Second Name:").pack(pady=5)
entry2 = tk.Entry(root, font=("Arial", 12))
entry2.pack(pady=5)

tk.Button(root, text="Calculate Love %", command=calculate, bg="pink", font=("Arial", 12)).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 14), fg="red")
result_label.pack(pady=20)

root.mainloop()
