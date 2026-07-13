import tkinter as tk
from PIL import Image, ImageTk
import random
import json
import os
import winsound

root = tk.Tk()
root.title("📚 Study Buddy")
root.geometry("900x600")
root.resizable(False, False)
root.configure(bg="#F5F7FA")

FOCUS_TIME = 25 * 60
BREAK_TIME = 5 * 60

time_left = FOCUS_TIME
mode = "focus"
running = False
timer_job = None

STATS_FILE = "data/stats.json"

def load_stats():
    if not os.path.exists(STATS_FILE):
        return {"sessions": 0}
    with open(STATS_FILE, "r") as f:
        return json.load(f)

def save_stats(data):
    with open(STATS_FILE, "w") as f:
        json.dump(data, f)

stats = load_stats()

normal_img = Image.open("assets/dog_normal.png").resize((220, 220))
study_img = Image.open("assets/dog_study.png").resize((220, 220))
blink_img = Image.open("assets/dog_blink.png").resize((220, 220))
happy_img = Image.open("assets/dog_happy.png").resize((220, 220))

normal_photo = ImageTk.PhotoImage(normal_img)
study_photo = ImageTk.PhotoImage(study_img)
blink_photo = ImageTk.PhotoImage(blink_img)
happy_photo = ImageTk.PhotoImage(happy_img)

def update_timer():
    global time_left, running, timer_job, mode

    minutes = time_left // 60
    seconds = time_left % 60
    timer_label.config(text=f"{minutes:02}:{seconds:02}")

    if running and time_left > 0:
        time_left -= 1
        timer_job = root.after(1000, update_timer)

    elif time_left == 0:
        winsound.Beep(1000, 300)

        if mode == "focus":
            stats["sessions"] += 1
            save_stats(stats)
            progress.config(text=f"Today's Sessions: ⭐ {stats['sessions']}")

            status_label.config(text="🎉 Focus Complete! Take a break")
            buddy_label.config(image=happy_photo)

            mode = "break"
            time_left = BREAK_TIME

        else:
            status_label.config(text="💪 Break Over! Back to focus")
            buddy_label.config(image=study_photo)

            mode = "focus"
            time_left = FOCUS_TIME

        update_timer()

def start_timer():
    global running
    if not running:
        running = True
        status_label.config(text="Stay Focused 📖")
        buddy_label.config(image=study_photo)
        update_timer()

def pause_timer():
    global running
    running = False
    status_label.config(text="Paused 😴")
    buddy_label.config(image=normal_photo)

    if timer_job:
        root.after_cancel(timer_job)

def reset_timer():
    global running, time_left, mode
    running = False
    mode = "focus"
    time_left = FOCUS_TIME
    timer_label.config(text="25:00")
    status_label.config(text="Let's study together!")
    buddy_label.config(image=normal_photo)

    if timer_job:
        root.after_cancel(timer_job)

def blink_animation():
    if running:
        buddy_label.config(image=blink_photo)
        root.after(200, lambda: buddy_label.config(image=study_photo))

    root.after(random.randint(2000, 5000), blink_animation)

title = tk.Label(root, text="📚 Study Buddy", font=("Arial", 28, "bold"), bg="#F5F7FA")
title.pack(pady=10)

buddy_label = tk.Label(root, image=normal_photo, bg="#F5F7FA")
buddy_label.pack()

status_label = tk.Label(root, text="Let's study together!", font=("Arial", 16), bg="#F5F7FA")
status_label.pack(pady=5)

timer_label = tk.Label(root, text="25:00", font=("Arial", 48, "bold"), bg="#F5F7FA")
timer_label.pack(pady=20)

btn_frame = tk.Frame(root, bg="#F5F7FA")
btn_frame.pack()

tk.Button(btn_frame, text="▶ Start", command=start_timer, width=10).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="⏸ Pause", command=pause_timer, width=10).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="🔄 Reset", command=reset_timer, width=10).grid(row=0, column=2, padx=5)

progress = tk.Label(root, text=f"Today's Sessions: ⭐ {stats['sessions']}", font=("Arial", 14), bg="#F5F7FA")
progress.pack(pady=20)

motivation = tk.Label(root, text='"Small progress every day adds up."', font=("Arial", 12, "italic"), bg="#F5F7FA")
motivation.pack()

blink_animation()
root.mainloop()