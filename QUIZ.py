import tkinter as tk
from tkinter import messagebox

# Questions (question, options, correct answer)
quiz = [
    ("Capital of India?", ["Delhi", "Mumbai", "Chennai", "Kolkata"], "Delhi"),
    ("5 + 3 = ?", ["5", "8", "10", "6"], "8"),
    ("Python is a?", ["Snake", "Programming Language", "Car", "Game"], "Programming Language")
]

current_q = 0
score = 0

def load_question():
    question, options, _ = quiz[current_q]
    question_label.config(text=question)

    for i in range(4):
        buttons[i].config(text=options[i])

def check_answer(selected):
    global current_q, score

    _, _, correct = quiz[current_q]

    if selected == correct:
        score += 1

    current_q += 1

    if current_q < len(quiz):
        load_question()
    else:
        messagebox.showinfo("Quiz Finished", f"Your Score: {score}/{len(quiz)}")
        root.quit()

# Window
root = tk.Tk()
root.title("Quiz App")
root.geometry("400x300")

question_label = tk.Label(root, text="", wraplength=350, font=("Arial", 14))
question_label.pack(pady=20)

buttons = []
for i in range(4):
    btn = tk.Button(root, text="", width=20,
                    command=lambda i=i: check_answer(buttons[i].cget("text")))
    btn.pack(pady=5)
    buttons.append(btn)

load_question()
root.mainloop()
