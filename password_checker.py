import tkinter as tk
from tkinter import ttk
import re
import math

# ---------- Entropy Calculation ----------
def calculate_entropy(password):
    pool = 0

    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"[0-9]", password):
        pool += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        pool += 32

    if pool == 0:
        return 0

    entropy = len(password) * math.log2(pool)
    return round(entropy, 2)


# ---------- Strength Check ----------
def check_strength():
    password = entry.get()
    score = 0

    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    entropy = calculate_entropy(password)

    progress["value"] = score * 20

    if score <= 2:
        result_label.config(text="Strength: Weak", fg="red")
    elif score <= 4:
        result_label.config(text="Strength: Medium", fg="orange")
    else:
        result_label.config(text="Strength: Strong", fg="green")

    entropy_label.config(text=f"Entropy: {entropy} bits")


# ---------- GUI Setup ----------
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x350")
root.resizable(False, False)

tk.Label(root, text="Password Strength Checker",
         font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(root, text="Enter Password:", font=("Arial", 11)).pack(pady=5)

entry = tk.Entry(root, show="*", width=30, font=("Arial", 11))
entry.pack(pady=5)

tk.Button(root, text="Check Strength",
          command=check_strength,
          bg="#4CAF50",
          fg="white",
          font=("Arial", 10)).pack(pady=10)

progress = ttk.Progressbar(root, length=250, maximum=100)
progress.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=5)

entropy_label = tk.Label(root, text="", font=("Arial", 10))
entropy_label.pack()

root.mainloop()
