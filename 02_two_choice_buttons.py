# ============================================================
# Tutorial 2: Two Choice Buttons (Tkinter)
# CodeHS sandbox type: Python Graphics (tkinter)
#
# Goal: Show story text with TWO option buttons.
# Each button updates the story Label (and the button labels).
# This is the middle step before a full CYOA.
#
# AI attribution: Portions of these tutorial materials were
# created with assistance from Cursor AI (Composer). Reviewed
# and adapted for AP CSP / CodeHS classroom use by Kimberly Morris.
# ============================================================

import tkinter as tk

window = tk.Tk()
window.title("Tutorial 2: Two Choice Buttons")
window.geometry("600x400")
window.configure(bg="white")

# Story text the player reads
story_label = tk.Label(
    window,
    text="You stand at a fork in the path.\nWhich way do you go?",
    font=("Arial", 16),
    bg="white",
    fg="black",
    justify="center",
    wraplength=520
)
story_label.pack(pady=40)


def choose_left():
    """What happens if the player picks the left path."""
    story_label.config(
        text="You go LEFT into a quiet forest.\nBirds sing in the trees."
    )
    # Optional: update button labels to match the new moment
    left_button.config(text="Sit and rest")
    right_button.config(text="Keep walking")


def choose_right():
    """What happens if the player picks the right path."""
    story_label.config(
        text="You go RIGHT toward a rushing river.\nThe water sparkles in the sun."
    )
    left_button.config(text="Drink some water")
    right_button.config(text="Build a raft")


# Two buttons = two choices (like typing 1 or 2 in a text CYOA)
left_button = tk.Button(
    window,
    text="Go left",
    command=choose_left,
    bg="#0080FF",
    fg="white",
    font=("Arial", 14),
    width=18,
    pady=8
)
left_button.pack(pady=8)

right_button = tk.Button(
    window,
    text="Go right",
    command=choose_right,
    bg="#00A86B",
    fg="white",
    font=("Arial", 14),
    width=18,
    pady=8
)
right_button.pack(pady=8)

# Try it: click each button and watch the Label (and buttons) change.
window.mainloop()
