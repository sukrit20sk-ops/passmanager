import tkinter as tk
from tkinter import ttk

def analyze_password(*args):
    password = password_var.get()
    length = len(password)
    
    # --- 1. Strength Logic (Per your requirements) ---
    if length == 0:
        strength_text, color, text_color = "", "SystemButtonFace", "black"
    elif length <= 5:
        strength_text, color, text_color = "Weak", "red", "white"
    elif 6 <= length <= 8:
        strength_text, color, text_color = "Medium", "yellow", "black"
    elif 9 <= length <= 12:
        strength_text, color, text_color = "Strong", "light green", "black"
    else:
        strength_text, color, text_color = "Very Strong", "dark green", "white"

    strength_label.config(text=strength_text, bg=color, fg=text_color)

    # --- 2. Hacker Bypass / Crack Time Feature ---
    # Simplified calculation: 
    # - Short/simple: Seconds
    # - Medium: Days
    # - Strong: Years
    # - Very Strong: Centuries
    if length == 0:
        crack_time = "N/A"
    elif length <= 4:
        crack_time = "Instantly"
    elif length <= 6:
        crack_time = "~2 minutes"
    elif length <= 8:
        crack_time = "~5 days"
    elif length <= 10:
        crack_time = "~12 years"
    elif length <= 12:
        crack_time = "~400 years"
    else:
        crack_time = "Centuries"

    bypass_label.config(text=f"Estimated Time to Bypass: {crack_time}")

# Root Setup
root = tk.Tk()
root.title("Length Converter App") # Title kept per original request
root.geometry("400x400")
root.configure(bg="#f0f0f0")

# Main Container
main_frame = tk.Frame(root, bg="#f0f0f0")
main_frame.place(relx=0.5, rely=0.5, anchor="center")

# Widgets
tk.Label(main_frame, text="Security Dashboard", font=("Helvetica", 16, "bold"), bg="#f0f0f0").pack(pady=10)

tk.Label(main_frame, text="Enter Password:", bg="#f0f0f0").pack()
password_var = tk.StringVar()
password_var.trace_add("write", analyze_password)

password_entry = tk.Entry(main_frame, textvariable=password_var, show="•", width=25, font=("Arial", 12))
password_entry.pack(pady=10)

# Strength Indicator
strength_label = tk.Label(main_frame, text="", font=("Arial", 10, "bold"), width=20, height=2)
strength_label.pack(pady=10)

# Hacker Bypass Feature
bypass_label = tk.Label(main_frame, text="Estimated Time to Bypass: N/A", font=("Arial", 9, "italic"), bg="#f0f0f0", fg="#555")
bypass_label.pack(pady=10)

# Footer
tk.Label(main_frame, text="Use numbers, symbols, and caps for better security.", font=("Arial", 8), bg="#f0f0f0", fg="gray").pack(pady=20)

root.mainloop()

#mam i made this much better one 