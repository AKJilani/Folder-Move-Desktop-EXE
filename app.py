import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext


# ================= LOGIC =================

def get_latest_files(source):
    projects = {}

    for file in os.listdir(source):
        full_path = os.path.join(source, file)

        if not os.path.isfile(full_path):
            continue

        if '-' not in file:
            continue

        project = file.split('-')[0]
        mtime = os.path.getmtime(full_path)

        if project not in projects or mtime > projects[project][1]:
            projects[project] = (full_path, mtime)

    return projects


def start_process():
    source = source_entry.get()
    dest = dest_entry.get()
    mode = operation.get()  # MOVE or COPY

    if not os.path.isdir(source):
        messagebox.showerror("Error", "Invalid source folder")
        return

    if not os.path.isdir(dest):
        messagebox.showerror("Error", "Invalid destination folder")
        return

    log.delete('1.0', tk.END)

    latest_files = get_latest_files(source)

    for project, (file_path, _) in latest_files.items():
        try:
            target = os.path.join(dest, os.path.basename(file_path))

            if mode == "MOVE":
                shutil.move(file_path, target)
            else:
                shutil.copy2(file_path, target)

            log.insert(tk.END, f"{mode}: {os.path.basename(file_path)}\n")

        except Exception as e:
            log.insert(tk.END, f"FAILED: {file_path} | {e}\n")

    messagebox.showinfo("Done", f"{len(latest_files)} projects processed")


def browse(entry):
    path = filedialog.askdirectory()
    if path:
        entry.delete(0, tk.END)
        entry.insert(0, path)


# ================= UI =================

root = tk.Tk()
root.title("Latest Backup Manager")
root.geometry("1200x900")
root.configure(bg="#121212")


def styled_label(text):
    return tk.Label(
        root,
        text=text,
        bg="#121212",
        fg="#ffffff",
        font=("Arial", 10, "bold")
    )


# ---------- Source ----------
styled_label("Source Folder").pack(pady=(10, 5))
source_entry = tk.Entry(
    root,
    width=150,
    bg="#1e1e1e",
    fg="white",
    insertbackground="white"
)
source_entry.pack()

tk.Button(
    root,
    text="Browse",
    bg="#2d3436",
    fg="white",
    width=15,
    command=lambda: browse(source_entry)
).pack(pady=5)

# ---------- Destination ----------
styled_label("Destination Folder").pack(pady=(10, 5))
dest_entry = tk.Entry(
    root,
    width=150,
    bg="#1e1e1e",
    fg="white",
    insertbackground="white"
)
dest_entry.pack()

tk.Button(
    root,
    text="Browse",
    bg="#2d3436",
    fg="white",
    width=15,
    command=lambda: browse(dest_entry)
).pack(pady=5)

# ---------- Operation ----------
styled_label("Operation Mode").pack(pady=(15, 5))

operation = tk.StringVar(value="MOVE")

tk.Radiobutton(
    root,
    text="MOVE (Recommended)",
    variable=operation,
    value="MOVE",
    bg="#121212",
    fg="white",
    selectcolor="#121212",
    activebackground="#121212"
).pack()

tk.Radiobutton(
    root,
    text="COPY (Keep Original)",
    variable=operation,
    value="COPY",
    bg="#121212",
    fg="white",
    selectcolor="#121212",
    activebackground="#121212"
).pack()

# ---------- Start Button ----------
tk.Button(
    root,
    text="START",
    bg="#0984e3",
    fg="white",
    font=("Arial", 12, "bold"),
    width=50,
    command=start_process
).pack(pady=15)

# ---------- Log ----------
log = scrolledtext.ScrolledText(
    root,
    width=200,
    height=100,
    bg="#000000",
    fg="#00ff9c",
    insertbackground="white"
)
log.pack(pady=10)

root.mainloop()
# ================= END =================