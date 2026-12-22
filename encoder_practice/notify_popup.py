import sys
import subprocess
from pathlib import Path


def show_popup(title, message):
    import tkinter as tk
    from tkinter import ttk

    root = tk.Tk()
    root.title(title)
    root.geometry("500x280")
    root.attributes("-topmost", True)
    root.after(
        500,
        lambda: root.attributes("-topmost", False),
    )

    frame = ttk.Frame(root, padding=20)
    frame.pack(fill="both", expand=True)

    ttk.Label(
        frame,
        text=title,
        font=("TkDefaultFont", 16, "bold"),
    ).pack(anchor="w", pady=(0, 15))

    ttk.Label(
        frame,
        text=message,
        font=("TkDefaultFont", 11),
        justify="left",
        wraplength=450,
    ).pack(anchor="w", fill="x")

    ttk.Button(
        frame,
        text="확인",
        command=root.destroy,
    ).pack(side="bottom", anchor="e")

    root.mainloop()


def notify_popup(title, message):
    subprocess.Popen(
        [
            sys.executable,
            str(Path(__file__).resolve()),
            title,
            message,
        ],
        stdin=subprocess.DEVNULL,
    )


if __name__ == "__main__":
    show_popup(sys.argv[1], sys.argv[2])