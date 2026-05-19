import customtkinter as ctk
import re
import hashlib
from tkinter import messagebox

# ---------------- WINDOW SETUP ---------------- #

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Cyber Security Password Strength Checker")
app.geometry("600x500")
app.resizable(False, False)

# ---------------- FUNCTIONS ---------------- #

common_passwords = [
    "123456",
    "password",
    "admin",
    "qwerty",
    "abc123",
    "111111"
]

def calculate_entropy(password):
    charset = 0

    if re.search(r"[a-z]", password):
        charset += 26

    if re.search(r"[A-Z]", password):
        charset += 26

    if re.search(r"[0-9]", password):
        charset += 10

    if re.search(r"[!@#$%^&*()_+=-]", password):
        charset += 32

    if charset == 0:
        return 0

    entropy = len(password) * (charset.bit_length())
    return round(entropy, 2)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def check_password():

    password = password_entry.get()

    if password == "":
        messagebox.showwarning("Warning", "Please Enter Password")
        return

    score = 0
    suggestions = []

    # Length Check
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters")

    # Uppercase Check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters")

    # Lowercase Check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters")

    # Number Check
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add numbers")

    # Special Character Check
    if re.search(r"[!@#$%^&*()_+=-]", password):
        score += 1
    else:
        suggestions.append("Add special characters")

    # Common Password Check
    if password.lower() in common_passwords:
        strength = "Very Weak"
        color = "red"
    else:

        if score <= 2:
            strength = "Weak"
            color = "red"

        elif score <= 4:
            strength = "Medium"
            color = "orange"

        else:
            strength = "Strong"
            color = "green"

    # Entropy
    entropy = calculate_entropy(password)

    # Hashing
    hashed = hash_password(password)

    # OUTPUTS
    result_label.configure(
        text=f"Password Strength: {strength}",
        text_color=color
    )

    entropy_label.configure(
        text=f"Entropy Score: {entropy}"
    )

    hash_textbox.delete("1.0", "end")
    hash_textbox.insert("end", hashed)

    suggestion_box.delete("1.0", "end")

    if suggestions:
        for s in suggestions:
            suggestion_box.insert("end", f"• {s}\n")
    else:
        suggestion_box.insert("end", "Excellent Password!")

# ---------------- UI DESIGN ---------------- #

title = ctk.CTkLabel(
    app,
    text="Password Strength Checker",
    font=("Arial", 28, "bold")
)
title.pack(pady=20)

subtitle = ctk.CTkLabel(
    app,
    text="Cyber Security GUI Project",
    font=("Arial", 16)
)
subtitle.pack(pady=5)

password_entry = ctk.CTkEntry(
    app,
    placeholder_text="Enter Your Password",
    width=400,
    height=40,
    show="*",
    font=("Arial", 16)
)
password_entry.pack(pady=20)

check_button = ctk.CTkButton(
    app,
    text="Check Password",
    command=check_password,
    width=200,
    height=40,
    font=("Arial", 16, "bold")
)
check_button.pack(pady=10)

result_label = ctk.CTkLabel(
    app,
    text="Password Strength:",
    font=("Arial", 20, "bold")
)
result_label.pack(pady=15)

entropy_label = ctk.CTkLabel(
    app,
    text="Entropy Score:",
    font=("Arial", 16)
)
entropy_label.pack(pady=5)

suggestion_title = ctk.CTkLabel(
    app,
    text="Suggestions:",
    font=("Arial", 18, "bold")
)
suggestion_title.pack(pady=10)

suggestion_box = ctk.CTkTextbox(
    app,
    width=450,
    height=80,
    font=("Arial", 14)
)
suggestion_box.pack(pady=5)

hash_title = ctk.CTkLabel(
    app,
    text="SHA-256 Hashed Password:",
    font=("Arial", 18, "bold")
)
hash_title.pack(pady=10)

hash_textbox = ctk.CTkTextbox(
    app,
    width=450,
    height=80,
    font=("Arial", 12)
)
hash_textbox.pack(pady=5)

# ---------------- RUN APP ---------------- #

app.mainloop()
