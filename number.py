import tkinter as tk
import random
def start_game():
    global secret_number, attempts, max_num
    attempts = 0
    guesses_list.delete(0, tk.END)
    
    level = difficulty.get()
    if level == "Easy":
        max_num = 50
    elif level == "Medium":
        max_num = 100
    else:
        max_num = 500
    
    secret_number = random.randint(1, max_num)
    show_message(f"🎯 Game started! Guess a number between 1 and {max_num}.", "#FFD700")
    guess_entry.delete(0, tk.END)
    guess_entry.focus()  # focus input

def check_guess():
    global attempts
    try:
        guess = int(guess_entry.get())
        attempts += 1
        guesses_list.insert(tk.END, guess)
    except ValueError:
        show_message("❌ Enter a valid number.", "red")
        guess_entry.delete(0, tk.END)
        guess_entry.focus()
        return
    
    if guess < secret_number:
        show_message(f"🔻 {guess} is too low!", "orange")
        guess_entry.delete(0, tk.END)
        guess_entry.focus()
    elif guess > secret_number:
        show_message(f"🔺 {guess} is too high!", "orange")
        guess_entry.delete(0, tk.END)
        guess_entry.focus()
    else:
        show_message(f"🎉 Correct! {guess} in {attempts} tries!", "lightgreen")
        
def add_digit(digit):
    guess_entry.insert(tk.END, str(digit))

def clear_entry():
    guess_entry.delete(0, tk.END)

def backspace():
    current = guess_entry.get()
    guess_entry.delete(0, tk.END)
    guess_entry.insert(0, current[:-1])

def show_message(text, color):
    result_label.config(text=text, fg=color)
    fade_text(result_label, color, "#FFFFFF")

def fade_text(widget, from_color, to_color, steps=15, delay=60):
    """Smoothly transition color from bright to normal"""
    from_rgb = widget.winfo_rgb(from_color)
    to_rgb = widget.winfo_rgb(to_color)
    
    dr = (to_rgb[0] - from_rgb[0]) // steps
    dg = (to_rgb[1] - from_rgb[1]) // steps
    db = (to_rgb[2] - from_rgb[2]) // steps
    
    def step(i=0, r=from_rgb[0], g=from_rgb[1], b=from_rgb[2]):
        if i <= steps:
            color = f"#{r//256:02x}{g//256:02x}{b//256:02x}"
            widget.config(fg=color)
            widget.after(delay, step, i+1, r+dr, g+dg, b+db)
    step()

def add_hover_effect(widget, base_color, hover_color):
    def on_enter(e):
        widget.config(bg=hover_color)
    def on_leave(e):
        widget.config(bg=base_color)
    widget.bind("<Enter>", on_enter)
    widget.bind("<Leave>", on_leave)

root = tk.Tk()
root.title("🎮 Number Guessing Game")
root.geometry("1000x650")
root.config(bg="#1c1c2b")

content = tk.Frame(root, bg="#2b2d42", bd=3, relief="ridge")
content.place(relx=0.5, rely=0.5, anchor="center")

title_label = tk.Label(content, text="🔢 Guess the Number!", 
                       font=("Segoe UI", 22, "bold"),
                       bg="#2b2d42", fg="#f8f8f8")
title_label.grid(row=0, column=0, columnspan=2, pady=15)


difficulty_frame = tk.Frame(content, bg="#2b2d42")
difficulty_frame.grid(row=1, column=0, columnspan=2, pady=10)

tk.Label(difficulty_frame, text="🎯 Difficulty:", font=("Segoe UI", 12, "bold"),
         bg="#2b2d42", fg="white").pack(side=tk.LEFT, padx=5)

difficulty = tk.StringVar(value="Medium")
for text, color in [("Easy", "lightgreen"), ("Medium", "yellow"), ("Hard", "red")]:
    tk.Radiobutton(difficulty_frame, text=text, variable=difficulty, value=text,
                   bg="#2b2d42", fg=color, selectcolor="#2b2d42",
                   font=("Segoe UI", 11, "bold")).pack(side=tk.LEFT, padx=8)

guess_entry = tk.Entry(content, font=("Segoe UI", 16), justify="center",
                       width=12, relief="solid", bd=2)
guess_entry.grid(row=2, column=0, columnspan=2, pady=10)

check_btn = tk.Button(content, text="✅ Check Guess", command=check_guess,
                      bg="#00BFFF", fg="white", font=("Segoe UI", 12, "bold"), width=15, height=2)
check_btn.grid(row=3, column=0, padx=5, pady=5)

start_btn = tk.Button(content, text="🔄 New Game", command=start_game,
                      bg="#4CAF50", fg="white", font=("Segoe UI", 12, "bold"), width=15, height=2)
start_btn.grid(row=3, column=1, padx=5, pady=5)

add_hover_effect(check_btn, "#00BFFF", "#1E90FF")
add_hover_effect(start_btn, "#4CAF50", "#45a049")

numpad_frame = tk.Frame(content, bg="#2b2d42")
numpad_frame.grid(row=4, column=0, columnspan=2, pady=15)

digits = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
    ["C", 0, "⌫"]
]

for r, row in enumerate(digits):
    for c, val in enumerate(row):
        if val == "C":
            cmd = clear_entry
        elif val == "⌫":
            cmd = backspace
        else:
            cmd = lambda v=val: add_digit(v)
        btn = tk.Button(numpad_frame, text=str(val), command=cmd,
                        width=6, height=2, font=("Segoe UI", 12, "bold"),
                        bg="#3a3d5c", fg="white", relief="flat",
                        activebackground="#5c5f7a", activeforeground="white")
        btn.grid(row=r, column=c, padx=5, pady=5)
        add_hover_effect(btn, "#3a3d5c", "#50527a")

result_label = tk.Label(content, text="👉 Select difficulty & start a game!",
                        font=("Segoe UI", 12, "bold"),
                        bg="#2b2d42", fg="white", wraplength=400, justify="center")
result_label.grid(row=5, column=0, columnspan=2, pady=10)

history_frame = tk.Frame(content, bg="#2b2d42")
history_frame.grid(row=0, column=2, rowspan=6, padx=20, pady=10, sticky="ns")

tk.Label(history_frame, text="📋 Guesses", font=("Segoe UI", 14, "bold"),
         bg="#2b2d42", fg="white").pack(pady=5)

guesses_list = tk.Listbox(history_frame, font=("Segoe UI", 12), width=18, height=15,
                          bg="#3a3d5c", fg="white", bd=0,
                          highlightthickness=0, selectbackground="#5c5f7a")
guesses_list.pack(pady=5)
root.bind("<Return>", lambda event: check_guess())
root.mainloop()
