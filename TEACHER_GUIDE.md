# Tkinter CYOA GUI Tutorials (2026) — Teacher Guide

## AI attribution

Portions of these tutorial materials were created with assistance from Cursor AI (Composer). Reviewed and adapted for AP CSP / CodeHS classroom use by Kimberly Morris.

## Decision: Tkinter only

This year’s **optional** GUI path uses **Tkinter** (CodeHS sandbox type: *Python Graphics (tkinter)*).

Why Tkinter for a text CYOA (story text + two choice buttons):

- `Button(..., command=my_function)` matches how students already think about functions
- Story text = `Label`; choices = `Button` — no drawing rectangles or hit-testing
- No game loop, `blit`, or collision math (Pygame overhead for a non-game UI)
- Brython adds HTML/DOM concepts not taught in class

**Support Tkinter for GUI questions this year.** Students who already prefer Pygame may still use last year’s sandboxes (links below); you do not need to maintain a second tutorial track.

Graphics remain **optional**. A finished text CYOA is complete without these files.

## Suggested assign order

| Order | File | Goal | Done when |
|------:|------|------|-----------|
| 1 | `01_button_basics.py` | Window, Label, one Button; click updates the Label | Clicking the button changes the on-screen text |
| 2 | `02_two_choice_buttons.py` | Story Label + two choice Buttons | Each button updates the story (and button labels) |
| 3 | `03_mini_cyoa_gui.py` | Mini adventure with a scenes dictionary | Student can play start → choices → ending → Restart; can swap in their own scene text |
| 4 (optional) | `04_optional_clickable_images.py` | Image buttons between screens | Home ↔ About switch using image Buttons |

Assign after students have a working **text** CYOA. Frame Tutorial 3 as: “put your scenes into this shell.”

## CodeHS setup

1. Create a new sandbox: **Python Graphics (tkinter)** (not plain Python 3, not Pygame).
2. Paste the tutorial’s `.py` code into `main.py` (or replace `main.py`).
3. Click **Run**.
4. For Tutorial 4 only: upload image files (e.g. `home.png`, `info.png`) into the sandbox file tree next to `main.py`.

Students can also fork a shared sandbox you create from each file.

## How Tutorial 3 maps to a text CYOA

Text version students already know:

- `print(story)` → show text
- `input("1 or 2?")` → choose next scene
- `if choice == "1":` → go to another scene

GUI version in `03_mini_cyoa_gui.py`:

- Story `Label` shows the scene text
- Two `Button`s replace typing 1 or 2
- A **scenes dictionary** stores text + which scene each button leads to
- `show_scene(name)` updates the window for the current scene

Students should keep their story logic in the dictionary (or similar structure) and treat the Tkinter window as the display/input layer.

## Last year’s sandboxes (Pygame / older Tkinter)

Keep for reference or advanced students; do not require them this year:

- [Pygame button tutorial](https://codehs.com/sandbox/id/pygame-button-tutorial-6FRrD4)
- [Pygame multi-screen app](https://codehs.com/sandbox/id/pygame-app-with-clickable-screens-w2xatz)
- [Pygame “images as clickable”](https://codehs.com/sandbox/id/using-images-as-clickable-gWRAV2) — note: that sandbox is bouncing text, not clickable images
- [Tkinter button tutorial](https://codehs.com/sandbox/id/tkinter-button-tutorial-Xg7Lu7)
- [Tkinter clickable images](https://codehs.com/sandbox/id/tkinter-clickable-images-lr7HGl)

## Classroom tips

- One concept at a time: do not skip from Tutorial 1 straight to a full game.
- When debugging, ask: “Does the button have a `command=`?” and “Does something call `.config(...)` or `show_scene(...)`?”
- Image buttons (Tutorial 4) are polish only — text buttons are enough for Create Task storytelling.
