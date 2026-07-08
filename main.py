import os
import random
import tkinter as tk
from PIL import Image, ImageTk
import pygame

# -----------------------------
# Configuration
# -----------------------------

ASSET_FOLDER = "assets"

IMAGE_SIZE = 300
PADDING = 20
COLUMNS = 4

# -----------------------------
# Initialize sound
# -----------------------------

pygame.mixer.init()

# -----------------------------
# Load animal data
# -----------------------------

animals = []

for folder in sorted(os.listdir(ASSET_FOLDER)):
    path = os.path.join(ASSET_FOLDER, folder)

    if not os.path.isdir(path):
        continue

    image = None
    sounds = []

    for file in os.listdir(path):
        lower = file.lower()

        if lower.endswith((".jpg", ".jpeg", ".png")):
            image = os.path.join(path, file)

        elif lower.endswith((".wav", ".mp3", ".ogg")):
            sounds.append(os.path.join(path, file))

    if image and sounds:
        animals.append({
            "name": folder,
            "image": image,
            "sounds": sounds
        })

# -----------------------------
# Play sound
# -----------------------------

def play_sound(animal):
    sound = random.choice(animal["sounds"])
    pygame.mixer.music.load(sound)
    pygame.mixer.music.play()

# -----------------------------
# GUI
# -----------------------------

root = tk.Tk()
root.title("Animal Sounds")
root.attributes("-fullscreen", True)

canvas = tk.Canvas(root, bg="white", highlightthickness=0)
canvas.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)
scrollbar.pack(side="right", fill="y")

canvas.configure(yscrollcommand=scrollbar.set)

frame = tk.Frame(canvas, bg="white")

frame_window = canvas.create_window(
    0,
    0,
    window=frame,
    anchor="nw"
)

photos = []

# -----------------------------
# Build grid
# -----------------------------

for i, animal in enumerate(animals):

    img = Image.open(animal["image"])
    img = img.resize((IMAGE_SIZE, IMAGE_SIZE))

    photo = ImageTk.PhotoImage(img)
    photos.append(photo)

    btn = tk.Button(
        frame,
        image=photo,
        command=lambda a=animal: play_sound(a),
        borderwidth=0,
        highlightthickness=0,
        bg="white",
        activebackground="white"
    )

    r = i // COLUMNS
    c = i % COLUMNS

    btn.grid(
        row=r,
        column=c,
        padx=PADDING,
        pady=PADDING
    )

# -----------------------------
# Center the grid
# -----------------------------

def update_layout(event=None):

    frame.update_idletasks()

    frame_width = frame.winfo_reqwidth()
    canvas_width = canvas.winfo_width()

    x = max((canvas_width - frame_width) // 2, 0)

    canvas.coords(frame_window, x, 0)
    canvas.configure(scrollregion=canvas.bbox("all"))

frame.bind("<Configure>", update_layout)
canvas.bind("<Configure>", update_layout)

# -----------------------------
# Mouse wheel (macOS, Windows, Linux)
# -----------------------------

def mousewheel(event):

    # macOS / Windows
    if hasattr(event, "delta") and event.delta != 0:

        # macOS gives small deltas
        if root.tk.call("tk", "windowingsystem") == "aqua":
            canvas.yview_scroll(-event.delta, "units")
        else:
            canvas.yview_scroll(int(-event.delta / 120), "units")

    # Linux
    elif event.num == 4:
        canvas.yview_scroll(-1, "units")

    elif event.num == 5:
        canvas.yview_scroll(1, "units")


root.bind_all("<MouseWheel>", mousewheel)
root.bind_all("<Button-4>", mousewheel)
root.bind_all("<Button-5>", mousewheel)

# -----------------------------
# ESC exits
# -----------------------------

root.bind("<Escape>", lambda e: root.destroy())

update_layout()

root.mainloop()