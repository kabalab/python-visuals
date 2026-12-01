# ============================================================
# Tutorial 1: Button Basics (Tkinter)
# CodeHS sandbox type: Python Graphics (tkinter)
#
# Goal: Create a window with a Label and a Button.
# When the button is clicked, the Label text updates on screen.
#
# AI attribution: Portions of these tutorial materials were
# created with assistance from Cursor AI (Composer). Reviewed
# and adapted for AP CSP / CodeHS classroom use by Kimberly Morris.
# ============================================================

import tkinter as tk

# --- Create the main window ---
window = tk.Tk()
window.title("Tutorial 1: Button Basics")
window.geometry("600x400")
window.configure(bg="white")

# --- Label: text that appears on the screen ---
# We keep a reference (message_label) so we can change it later.
message_label = tk.Label(
    window,
    text="Welcome! Click the button below.",
    font=("Arial", 18),
    bg="white",
    fg="black",
    wraplength=500  # wraps long lines so text stays readable
)
message_label.pack(pady=50)


# --- Callback function: runs when the button is clicked ---
# In a text program you might use print(). Here we update the Label
# so the player sees the change in the window.
def on_button_click():
    message_label.config(text="You clicked the button!")


# --- Button: command= tells Tkinter WHICH function to call on click ---
button = tk.Button(
    window,
    text="Click Me",
    command=on_button_click,  # do NOT write on_button_click() with parentheses
    bg="#0080FF",
    fg="white",
    font=("Arial", 18),
    padx=20,
    pady=10
)
button.pack(pady=20)

# --- Start the event loop (keeps the window open and listening) ---
window.mainloop()
