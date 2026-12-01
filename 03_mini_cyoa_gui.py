# ============================================================
# Tutorial 3: Mini CYOA with a GUI (Tkinter)
# CodeHS sandbox type: Python Graphics (tkinter)
#
# Goal: A tiny choose-your-own-adventure with:
#   - story text on the screen
#   - two choice buttons
#   - scenes stored in a dictionary (like many text CYOAs)
#   - a Restart button on ending scenes
#
# Text CYOA → GUI mapping:
#   print(story)          → story Label
#   input("1 or 2?")      → two Buttons
#   if choice == "1": ... → button command goes to next scene name
#
# AI attribution: Portions of these tutorial materials were
# created with assistance from Cursor AI (Composer). Reviewed
# and adapted for AP CSP / CodeHS classroom use by Kimberly Morris.
# ============================================================

import tkinter as tk

# ------------------------------------------------------------
# SCENES: put YOUR story here.
# Each scene has:
#   "text"    → what the player reads
#   "choices" → list of (button_label, next_scene_name)
#               Use an empty list [] for an ending.
# ------------------------------------------------------------
scenes = {
    "start": {
        "text": "You wake up in a small village.\nA dirt road leads north to the hills.\nA wooden bridge leads east over the river.",
        "choices": [
            ("Go north to the hills", "hills"),
            ("Cross the bridge east", "bridge"),
        ],
    },
    "hills": {
        "text": "The hills are windy and cold.\nYou find a cave entrance... and a narrow trail higher up.",
        "choices": [
            ("Enter the cave", "cave"),
            ("Climb the trail", "peak"),
        ],
    },
    "bridge": {
        "text": "Halfway across the bridge, a troll blocks your path!\nIt demands a riddle... or a shiny coin.",
        "choices": [
            ("Answer the riddle", "riddle"),
            ("Offer a coin", "coin"),
        ],
    },
    "cave": {
        "text": "Inside the cave you discover a glowing chest.\nYou open it and find a map home.\nYOU WIN!",
        "choices": [],  # ending — no choices
    },
    "peak": {
        "text": "At the peak, a storm rolls in.\nYou slip on the rocks and tumble back to the village.\nTry again!",
        "choices": [],
    },
    "riddle": {
        "text": "The troll asks: 'What has keys but no locks?'\nYou say: 'A piano!'\nThe troll laughs and lets you pass. YOU WIN!",
        "choices": [],
    },
    "coin": {
        "text": "You hand over your last coin.\nThe troll shrugs and walks away.\nYou cross safely — but now you're broke. YOU WIN (sort of)!",
        "choices": [],
    },
}

# ------------------------------------------------------------
# WINDOW + WIDGETS
# ------------------------------------------------------------
window = tk.Tk()
window.title("Tutorial 3: Mini CYOA GUI")
window.geometry("640x420")
window.configure(bg="white")

story_label = tk.Label(
    window,
    text="",
    font=("Arial", 15),
    bg="white",
    fg="black",
    justify="center",
    wraplength=560
)
story_label.pack(pady=30)

# Two choice buttons (reused for every scene)
choice1_button = tk.Button(
    window,
    text="",
    bg="#0080FF",
    fg="white",
    font=("Arial", 13),
    width=28,
    pady=6
)
choice1_button.pack(pady=6)

choice2_button = tk.Button(
    window,
    text="",
    bg="#00A86B",
    fg="white",
    font=("Arial", 13),
    width=28,
    pady=6
)
choice2_button.pack(pady=6)

# Shown only on ending scenes
restart_button = tk.Button(
    window,
    text="Restart",
    command=lambda: show_scene("start"),
    bg="#555555",
    fg="white",
    font=("Arial", 13),
    width=28,
    pady=6
)
# Do not pack yet — show_scene will pack it when needed


def clear_choice_buttons():
    """Hide both choice buttons (used on ending screens)."""
    choice1_button.pack_forget()
    choice2_button.pack_forget()


def show_scene(scene_name):
    """
    Update the window for one scene.
    This is the GUI version of moving to the next part of your story.
    """
    scene = scenes[scene_name]

    # 1) Update the story text (like print(...))
    story_label.config(text=scene["text"])

    # Hide restart unless this is an ending
    restart_button.pack_forget()

    choices = scene["choices"]

    if len(choices) == 0:
        # Ending scene: no choices, offer Restart
        clear_choice_buttons()
        restart_button.pack(pady=12)
        return

    # 2) Wire up button 1 → first choice
    label1, next1 = choices[0]
    choice1_button.config(
        text=label1,
        command=lambda: show_scene(next1)
    )
    choice1_button.pack(pady=6)

    # 3) Wire up button 2 → second choice (if there is one)
    if len(choices) >= 2:
        label2, next2 = choices[1]
        choice2_button.config(
            text=label2,
            command=lambda: show_scene(next2)
        )
        choice2_button.pack(pady=6)
    else:
        choice2_button.pack_forget()


# Start the adventure
show_scene("start")
window.mainloop()
