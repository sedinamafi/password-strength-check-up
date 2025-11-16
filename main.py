import tkinter as tk
from tkinter import messagebox

def check_password_strength():
    password = password_entry.get()
    length = len(password)
    strength_message = ""

    if length == 0:
        strength_message = "Password cannot be blank."
    elif length < 6:
        strength_message = "Very Weak (Length < 6)"
    elif 6 <= length < 10:
        strength_message = "Weak (Length 6-9)"
    elif 10 <= length < 14:
        strength_message = "Medium (Length 10-13)"
    elif 14 <= length < 18:
        strength_message = "Strong (Length 14-17)"
    else:
        strength_message = "Very Strong (Length >= 18)"

    strength_label.config(text=f"Strength: {strength_message}")

# Create the main application window
app = tk.Tk()
app.title("Password Strength Checker")
app.geometry("400x200")

# Create a label for password input
password_label = tk.Label(app, text="Enter Password:")
password_label.pack(pady=10)

# Create an entry widget for password input
password_entry = tk.Entry(app, show="*", width=30)  # show="*" hides the password
password_entry.pack(pady=5)

# Create a button to check strength
check_button = tk.Button(app, text="Check Strength", command=check_password_strength)
check_button.pack(pady=10)

# Create a label to display the strength
strength_label = tk.Label(app, text="Strength: ", font=("Arial", 12, "bold"))
strength_label.pack(pady=5)

# Run the Tkinter event loop
app.mainloop()