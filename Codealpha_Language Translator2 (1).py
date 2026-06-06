#pip install deep-translator pyperclip

import tkinter as tk
from tkinter import ttk,messagebox
from deep_translator import GoogleTranslator
import pyperclip

# Supported Languages
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko"
}

# Translate Function
def translate_text():
    text = input_text.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please enter text")
        return

    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    try:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))


# Copy Function
def copy_text():
    translated = output_text.get("1.0", tk.END).strip()

    if translated:
        pyperclip.copy(translated)
        messagebox.showinfo("Success", "Copied to Clipboard")


# GUI Window
root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("750x550")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Language Translation Tool",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

# Input Section
tk.Label(
    root,
    text="Enter Text",
    font=("Arial", 12)
).pack()

input_text = tk.Text(
    root,
    height=7,
    width=80
)
input_text.pack(pady=5)

# Language Selection
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(
    frame,
    text="Source Language"
).grid(row=0, column=0)

source_lang = ttk.Combobox(
    frame,
    values=list(languages.keys()),
    width=25
)
source_lang.set("English")
source_lang.grid(row=1, column=0, padx=20)

tk.Label(
    frame,
    text="Target Language"
).grid(row=0, column=1)

target_lang = ttk.Combobox(
    frame,
    values=list(languages.keys()),
    width=25
)
target_lang.set("Hindi")
target_lang.grid(row=1, column=1, padx=20)

# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

translate_btn = tk.Button(
    btn_frame,
    text="Translate",
    command=translate_text,
    bg="green",
    fg="white",
    width=15
)
translate_btn.grid(row=0, column=0, padx=10)

copy_btn = tk.Button(
    btn_frame,
    text="Copy",
    command=copy_text,
    bg="blue",
    fg="white",
    width=15
)
copy_btn.grid(row=0, column=1, padx=10)

# Output Section
tk.Label(
    root,
    text="Translated Text",
    font=("Arial", 12)
).pack()

output_text = tk.Text(
    root,
    height=7,
    width=80
)
output_text.pack(pady=5)

root.mainloop()