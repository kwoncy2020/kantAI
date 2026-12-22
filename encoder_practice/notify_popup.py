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


def notify_popup(title, message, log_path=None):

    if log_path is None:
        log_path = Path(__file__).resolve().parent / "encoding_log.txt"

    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    with open(log_path, "a", encoding="utf-8") as f:
        f.write(f"[{title}]\n")
        f.write(f"[{message}]\n")
        f.write("-"*30 + "\n\n")

    debug_path = log_path.parent / "popup_debug.log"

    cmd = [
                sys.executable,
                str(Path(__file__).resolve()),
                title,
                message,
            ]

    with open(debug_path, "a", encoding="utf-8") as f:
        f.write(f"Python: {sys.executable}\n")
        f.write(f"Script: {Path(__file__).resolve()}\n")
        f.flush()
        p = subprocess.Popen(
            cmd,
            stdin=subprocess.DEVNULL,
            stdout=f,
            stderr=f,
            start_new_session=True,
        )

    print(f"Popup PID: {p.pid}")
    return p
    
if __name__ == "__main__":
    show_popup(sys.argv[1], sys.argv[2])