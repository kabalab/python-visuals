# ============================================================
# Tutorial 4 (OPTIONAL): Clickable Image Buttons (Tkinter)
# CodeHS sandbox type: Python Graphics (tkinter)
#
# Goal: Switch between screens using Buttons that show images.
# Do this AFTER your text + two-button CYOA already works.
#
# CodeHS setup:
#   1. Upload home.png and info.png into the same sandbox folder
#      as main.py (use Upload in the file tree).
#   2. Paste this code into main.py and Run.
#
# If images are missing, the program still runs with text buttons.
#
# AI attribution: Portions of these tutorial materials were
# created with assistance from Cursor AI (Composer). Reviewed
# and adapted for AP CSP / CodeHS classroom use by Kimberly Morris.
# ============================================================

import tkinter as tk
from tkinter import PhotoImage

window = tk.Tk()
window.title("Tutorial 4: Clickable Images (Optional)")
window.geometry("600x400")
window.configure(bg="white")

# Try to load images. If files are missing, fall back to text buttons.
home_img = None
about_img = None
try:
    home_img = PhotoImage(file="home.png")
    about_img = PhotoImage(file="info.png")
    # Make images smaller if they are large (optional)
    home_img = home_img.subsample(4, 4)
    about_img = about_img.subsample(4, 4)
except tk.TclError:
    print("Image files not found. Using text buttons instead.")
    print("Upload home.png and info.png to this sandbox to use images.")


def clear_screen():
    """Remove all widgets so we can build a new screen."""
    for widget in window.winfo_children():
        widget.destroy()


def show_home_screen():
    """Home screen with a button that goes to About."""
    clear_screen()

    label = tk.Label(
        window,
        text="Welcome to the Home Screen!",
        font=("Arial", 18),
        bg="white"
    )
    label.pack(pady=40)

    if about_img is not None:
        about_button = tk.Button(
            window,
            image=about_img,
            command=show_about_screen,
            borderwidth=0,
            bg="white"
        )
    else:
        about_button = tk.Button(
            window,
            text="Go to About",
            command=show_about_screen,
            font=("Arial", 14),
            bg="#0080FF",
            fg="white",
            padx=16,
            pady=8
        )
    about_button.pack(pady=20)

    hint = tk.Label(
        window,
        text="Click the button to open the About screen.",
        font=("Arial", 11),
        bg="white",
        fg="#555555"
    )
    hint.pack(pady=10)


def show_about_screen():
    """About screen with a button that goes back Home."""
    clear_screen()

    label = tk.Label(
        window,
        text="This is the About Screen!",
        font=("Arial", 18),
        bg="white"
    )
    label.pack(pady=40)

    if home_img is not None:
        home_button = tk.Button(
            window,
            image=home_img,
            command=show_home_screen,
            borderwidth=0,
            bg="white"
        )
    else:
        home_button = tk.Button(
            window,
            text="Back to Home",
            command=show_home_screen,
            font=("Arial", 14),
            bg="#00A86B",
            fg="white",
            padx=16,
            pady=8
        )
    home_button.pack(pady=20)

    hint = tk.Label(
        window,
        text="Click the button to return Home.",
        font=("Arial", 11),
        bg="white",
        fg="#555555"
    )
    hint.pack(pady=10)


# Start on the Home screen
show_home_screen()
window.mainloop()
