import math
import tkinter as tk
from tkinter import ttk

# ---- СПИСКИ (тема: списки) ----
problems = ["5 + 3", "12 - 4", "6 * 7", "20 / 4",
            "√49", "5!", "9 + 1", "15 - 8",
            "3 * 4", "10 / 2", "√81", "4!"]

# ---- АРИФМЕТИКА и MATH (темы: арифметика, math) ----
answers = [5 + 3, 12 - 4, 6 * 7, 20 // 4,
           int(math.sqrt(49)), int(math.factorial(5)),
           9 + 1, 15 - 8,
           3 * 4, 10 // 2, int(math.sqrt(81)), int(math.factorial(4))]

index = 0
score = 0

def show_problem():
    global index
    if index >= len(problems):
        problem_var.set("🎉 Все примеры решены!")
        entry.config(state="disabled")
        return
    problem_var.set(problems[index] + " = ?")
    entry.config(state="normal")
    entry.delete(0, tk.END)
    entry.focus()

def check():
    global index, score
    if index >= len(problems):
        feedback_var.set("Нажми «Сброс»")
        return

    text = entry.get().strip()

    # ---- СТРОКИ и ЦИКЛЫ + МЕТОД isdigit() (темы: строки+циклы, методы строк) ----
    all_digits = True
    for ch in text:
        if not ch.isdigit():
            all_digits = False

    if text == "" or not all_digits:
        feedback_var.set("Введи целое число")
        return

    user = int(text)

    # ---- if (тема: условная конструкция) ----
    if user == answers[index]:
        score = score + 1
        feedback_var.set("✅ Верно!")
    else:
        feedback_var.set("❌ Неверно, ответ: " + str(answers[index]))

    # ---- арифметика для прогресса ----
    score_var.set("Счёт: " + str(score) + " / " + str(len(problems)))
    progress["value"] = score * 100 // len(problems)

    index = index + 1
    show_problem()

def reset():
    global index, score
    index = 0
    score = 0
    score_var.set("Счёт: 0 / " + str(len(problems)))
    progress["value"] = 0
    feedback_var.set("Поехали!")
    show_problem()

def show_all():
    # ---- цикл по списку (тема: списки, строки и циклы) ----
    text_out.delete("1.0", tk.END)
    i = 1
    for p in problems:
        text_out.insert(tk.END,
                        str(i) + ". " + p + " = " + str(answers[i - 1]) + "\n")
        i = i + 1

# ---- ОКНО (tk + ttk) ----
root = tk.Tk()
root.title("Тренажёр математики")
root.geometry("420x560")
root.resizable(False, False)

style = ttk.Style()
style.configure("Title.TLabel", font=("Arial", 15, "bold"))
style.configure("Problem.TLabel", font=("Arial", 22, "bold"), foreground="#004080")
style.configure("Info.TLabel", font=("Arial", 11))

ttk.Label(root, text="🧮 Тренажёр математики", style="Title.TLabel").pack(pady=10)

problem_var = tk.StringVar()
ttk.Label(root, textvariable=problem_var, style="Problem.TLabel").pack(pady=15)

entry = ttk.Entry(root, font=("Arial", 14), width=12, justify="center")
entry.pack(pady=5)

ttk.Button(root, text="Проверить", command=check).pack(pady=6)

feedback_var = tk.StringVar(value="Поехали!")
ttk.Label(root, textvariable=feedback_var, style="Info.TLabel").pack(pady=4)

score_var = tk.StringVar(value="Счёт: 0 / " + str(len(problems)))
ttk.Label(root, textvariable=score_var).pack()

progress = ttk.Progressbar(root, orient="horizontal", length=340,
                           mode="determinate", maximum=100)
progress.pack(pady=10)

frame_btn = ttk.Frame(root)
frame_btn.pack(pady=4)
ttk.Button(frame_btn, text="Сброс", command=reset).pack(side="left", padx=4)
ttk.Button(frame_btn, text="Все примеры", command=show_all).pack(side="left", padx=4)

frame_all = ttk.LabelFrame(root, text="Список примеров")
frame_all.pack(fill="x", padx=15, pady=8)

text_out = tk.Text(frame_all, height=6, width=42)
text_out.pack(padx=5, pady=5)

show_problem()
root.mainloop()

