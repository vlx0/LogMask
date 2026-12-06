"""Заменяет имя профиля в распространённых путях из журналов."""

import re
import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText


PROFILE_PATH = re.compile(
    r"(?<![\w/\\])("
    r"[A-Z]:[\\/](?:Users|Documents and Settings)[\\/]"
    r"|/(?:home|Users)/)"
    r"([^\\/\"'<>:\r\n\t|]{1,120})(?=[\\/])",
    re.IGNORECASE,
)


def mask_paths(text: str) -> tuple[str, int]:
    def replace(match):
        return match[1] + "<user>"

    return PROFILE_PATH.subn(replace, text)


def main():
    window = tk.Tk()
    window.title("LogMask · Имена профилей в логах")
    window.geometry("780x540")
    window.minsize(530, 380)
    panel = ttk.Frame(window, padding=16)
    panel.pack(fill="both", expand=True)
    ttk.Label(panel, text="Вставьте фрагмент лога или сообщения об ошибке").pack(anchor="w")
    source = ScrolledText(panel, height=8, wrap="none", font="TkFixedFont", undo=True)
    source.pack(fill="both", expand=True, pady=6)
    controls = ttk.Frame(panel)
    controls.pack(fill="x", pady=6)
    result = ScrolledText(panel, height=8, wrap="none", font="TkFixedFont", state="disabled")
    status = tk.StringVar(value="В предпросмотре имя папки профиля станет <user>.")

    def apply_mask():
        original = source.get("1.0", "end-1c")
        text, count = mask_paths(original)
        result.configure(state="normal")
        result.delete("1.0", "end")
        result.insert("1.0", text)
        result.configure(state="disabled")
        status.set(f"Заменено имён в путях — {count}.")
        copy.configure(state="normal" if text else "disabled")

    def copy_masked():
        window.clipboard_clear()
        window.clipboard_append(result.get("1.0", "end-1c"))
        status.set("Результат скопирован.")

    ttk.Button(controls, text="Скрыть имена", command=apply_mask).pack(side="left")
    copy = ttk.Button(controls, text="Копировать", command=copy_masked, state="disabled")
    copy.pack(side="left", padx=8)
    result.pack(fill="both", expand=True, pady=6)
    ttk.Label(panel, textvariable=status).pack(anchor="w")
    source.focus_set()
    window.mainloop()


if __name__ == "__main__":
    main()
