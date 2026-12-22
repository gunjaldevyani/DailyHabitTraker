import tkinter as tk
from tkinter import messagebox

# Concepts: Lists, Dictionaries, Loops, File Handling
FILE_NAME = "habits.txt"
POINTS_PER_HABIT = 10

DEFAULT_HABITS = [
    {"name": "Study Python", "done": False},
    {"name": "Read for 20 minutes", "done": False},
    {"name": "Exercise", "done": False},
    {"name": "Complete Tasks", "done": False},
]

habits = []


# ---------- FILE HANDLING ----------
def load_habits():
    loaded = []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")

                if len(parts) == 2 and parts[0]:
                    loaded.append({
                        "name": parts[0],
                        "done": parts[1] == "1"
                    })

    except FileNotFoundError:
        pass

    if loaded:
        return loaded

    return [habit.copy() for habit in DEFAULT_HABITS]


def save_habits():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for habit in habits:
            name = habit["name"].replace("|", "-").replace("\n", " ")
            status = "1" if habit["done"] else "0"
            file.write(f"{name}|{status}\n")


# ---------- HABIT FUNCTIONS ----------
def toggle_habit(index):
    habits[index]["done"] = not habits[index]["done"]
    refresh_habits()


def add_habit():
    name = habit_entry.get().strip()

    if not name:
        messagebox.showinfo(
            "Habit Required",
            "Please enter a habit name."
        )
        return

    for habit in habits:
        if habit["name"].lower() == name.lower():
            messagebox.showinfo(
                "Duplicate Habit",
                "This habit already exists."
            )
            return

    habits.append({"name": name, "done": False})
    habit_entry.delete(0, tk.END)
    refresh_habits()


def remove_habit(index):
    del habits[index]
    refresh_habits()


def reset_day():
    if messagebox.askyesno(
        "Reset Progress",
        "Mark all habits as incomplete?"
    ):
        for habit in habits:
            habit["done"] = False

        refresh_habits()


# ---------- UI HELPERS ----------
def make_button(parent, text, command, bg, fg,
                padx=12, pady=8):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=bg,
        fg=fg,
        activebackground=bg,
        activeforeground=fg,
        relief="flat",
        bd=0,
        padx=padx,
        pady=pady,
        cursor="hand2",
        font=("Segoe UI", 9, "bold")
    )


def summary_card(parent, title, value, accent):
    card = tk.Frame(
        parent,
        bg="#FFFFFF",
        highlightbackground="#E2E8F0",
        highlightthickness=1
    )
    card.pack(side="left", fill="both", expand=True, padx=5)

    tk.Label(
        card,
        text=title.upper(),
        font=("Segoe UI", 8, "bold"),
        bg="#FFFFFF",
        fg="#94A3B8"
    ).pack(anchor="w", padx=15, pady=(13, 5))

    value_label = tk.Label(
        card,
        text=value,
        font=("Segoe UI", 21, "bold"),
        bg="#FFFFFF",
        fg=accent
    )
    value_label.pack(anchor="w", padx=15, pady=(0, 13))

    return value_label


# ---------- REFRESH HABITS ----------
def refresh_habits():
    for widget in habit_list_frame.winfo_children():
        widget.destroy()

    completed = 0

    for index, habit in enumerate(habits):
        if habit["done"]:
            completed += 1

        card_bg = (
            "#F0FDF9" if habit["done"] else "#FFFFFF"
        )

        border_color = (
            "#B7F0DE" if habit["done"] else "#E2E8F0"
        )

        card = tk.Frame(
            habit_list_frame,
            bg=card_bg,
            highlightbackground=border_color,
            highlightthickness=1
        )
        card.pack(fill="x", pady=5, padx=2)

        status = "✓" if habit["done"] else "○"

        tk.Button(
            card,
            text=status,
            command=lambda i=index: toggle_habit(i),
            bg="#D1FAE5" if habit["done"] else "#F1F5F9",
            fg="#047857" if habit["done"] else "#64748B",
            activebackground="#D1FAE5",
            relief="flat",
            bd=0,
            width=3,
            font=("Segoe UI", 14, "bold"),
            cursor="hand2"
        ).pack(side="left", padx=12, pady=10)

        text_area = tk.Frame(card, bg=card_bg)
        text_area.pack(
            side="left",
            fill="x",
            expand=True,
            pady=10
        )

        tk.Label(
            text_area,
            text=habit["name"],
            font=("Segoe UI", 10, "bold"),
            bg=card_bg,
            fg="#64748B" if habit["done"] else "#172033",
            anchor="w"
        ).pack(anchor="w")

        detail = (
            f"COMPLETED  •  +{POINTS_PER_HABIT} POINTS"
            if habit["done"] else "DAILY HABIT"
        )

        tk.Label(
            text_area,
            text=detail,
            font=("Segoe UI", 8, "bold"),
            bg=card_bg,
            fg="#059669" if habit["done"] else "#94A3B8",
            anchor="w"
        ).pack(anchor="w", pady=(3, 0))

        make_button(
            card,
            "Remove",
            lambda i=index: remove_habit(i),
            "#FFF1F2",
            "#BE123C",
            padx=10,
            pady=7
        ).pack(side="right", padx=12)

    total = len(habits)
    percent = int(completed * 100 / total) if total else 0
    points = completed * POINTS_PER_HABIT

    count_label.config(text=f"{completed} / {total}")
    percent_label.config(text=f"{percent}%")
    score_label.config(text=str(points))

    # Progress bar: progress_fill is defined below
    progress_fill.place(
        relwidth=percent / 100,
        relheight=1
    )

    if total > 0 and completed == total:
        status_message.config(
            text="Amazing! All habits completed!"
        )
    else:
        status_message.config(
            text="One small step at a time. Keep going!"
        )

    save_habits()


# ---------- MAIN WINDOW ----------
root = tk.Tk()
root.title("Habitly - Daily Habit Tracker")
root.geometry("820x760")
root.minsize(650, 620)
root.configure(bg="#F5F7FB")


# Header
header = tk.Frame(
    root,
    bg="#172554",
    padx=30,
    pady=24
)
header.pack(fill="x")

top_line = tk.Frame(header, bg="#172554")
top_line.pack(fill="x")

tk.Label(
    top_line,
    text="✦  HABITLY",
    font=("Segoe UI", 12, "bold"),
    bg="#172554",
    fg="#A7F3D0"
).pack(side="left")

tk.Label(
    top_line,
    text="DAILY ROUTINE",
    font=("Segoe UI", 9, "bold"),
    bg="#172554",
    fg="#CBD5E1"
).pack(side="right")

tk.Label(
    header,
    text="Make today count.",
    font=("Segoe UI", 25, "bold"),
    bg="#172554",
    fg="#FFFFFF"
).pack(anchor="w", pady=(16, 3))

tk.Label(
    header,
    text="Build consistency, one habit at a time.",
    font=("Segoe UI", 11),
    bg="#172554",
    fg="#CBD5E1"
).pack(anchor="w")


# Summary cards
summary = tk.Frame(
    root,
    bg="#F5F7FB",
    padx=24,
    pady=18
)
summary.pack(fill="x")

count_label = summary_card(
    summary, "Habits Done", "0 / 0", "#172554"
)

percent_label = summary_card(
    summary, "Daily Progress", "0%", "#0D9488"
)

score_label = summary_card(
    summary, "Points Earned", "0", "#7C3AED"
)


# ---------- PROGRESS BAR ----------
# IMPORTANT: Define progress_fill before refresh_habits()
progress_bg = tk.Frame(
    root,
    bg="#DDE5EF",
    height=8
)
progress_bg.pack(
    fill="x",
    padx=29,
    pady=(0, 16)
)
progress_bg.pack_propagate(False)

progress_fill = tk.Frame(
    progress_bg,
    bg="#14B8A6"
)
progress_fill.place(
    relwidth=0,
    relheight=1
)


# Main content
content = tk.Frame(
    root,
    bg="#FFFFFF",
    highlightbackground="#E2E8F0",
    highlightthickness=1
)
content.pack(
    fill="both",
    expand=True,
    padx=29,
    pady=(0, 18)
)

section = tk.Frame(
    content,
    bg="#FFFFFF",
    padx=20,
    pady=18
)
section.pack(fill="x")

tk.Label(
    section,
    text="Today's habits",
    font=("Segoe UI", 16, "bold"),
    bg="#FFFFFF",
    fg="#172033"
).pack(side="left")

make_button(
    section,
    "↻  Reset Day",
    reset_day,
    "#EEF2FF",
    "#4338CA"
).pack(side="right")


# Add habit input
add_row = tk.Frame(
    content,
    bg="#F8FAFC",
    padx=10,
    pady=10
)
add_row.pack(fill="x", padx=20, pady=(0, 10))

habit_entry = tk.Entry(
    add_row,
    font=("Segoe UI", 10),
    bd=0,
    relief="flat",
    bg="#F8FAFC",
    fg="#172033",
    insertbackground="#172033"
)
habit_entry.pack(
    side="left",
    fill="x",
    expand=True,
    padx=8,
    ipady=8
)

habit_entry.bind(
    "<Return>",
    lambda event: add_habit()
)

make_button(
    add_row,
    "+  Add Habit",
    add_habit,
    "#2563EB",
    "#FFFFFF",
    padx=16,
    pady=10
).pack(side="right")


# Scrollable habit list
list_area = tk.Frame(content, bg="#FFFFFF")
list_area.pack(
    fill="both",
    expand=True,
    padx=18,
    pady=(0, 10)
)

canvas = tk.Canvas(
    list_area,
    bg="#FFFFFF",
    highlightthickness=0,
    bd=0
)

scrollbar = tk.Scrollbar(
    list_area,
    orient="vertical",
    command=canvas.yview
)

habit_list_frame = tk.Frame(
    canvas,
    bg="#FFFFFF"
)

habit_list_frame.bind(
    "<Configure>",
    lambda event: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

window_id = canvas.create_window(
    (0, 0),
    window=habit_list_frame,
    anchor="nw"
)

canvas.bind(
    "<Configure>",
    lambda event: canvas.itemconfigure(
        window_id,
        width=event.width
    )
)

canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")


# Mouse wheel scrolling
def scroll_list(event):
    canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )


canvas.bind_all("<MouseWheel>", scroll_list)


# Footer
footer = tk.Frame(
    root,
    bg="#F5F7FB",
    padx=30
)
footer.pack(fill="x", pady=(0, 14))

tk.Label(
    footer,
    text="●  SAVED LOCALLY",
    font=("Segoe UI", 8, "bold"),
    bg="#F5F7FB",
    fg="#0D9488"
).pack(side="left")

status_message = tk.Label(
    footer,
    text="One small step at a time. Keep going!",
    font=("Segoe UI", 9),
    bg="#F5F7FB",
    fg="#64748B"
)
status_message.pack(side="right")


# Start application
habits = load_habits()
refresh_habits()
habit_entry.focus_set()

root.mainloop()