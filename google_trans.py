from tkinter import *
from tkinter import ttk
from googletrans import Translator, LANGUAGES

# Main window
root = Tk()
root.title("Translator")
root.geometry("600x600")
root.config(bg='#2C3E50')

# Title
title = Label(root, text="Google Translator", font=("Helvetica", 28, "bold"), bg='#2C3E50', fg='white')
title.pack(pady=20)

# Language dropdowns
lang_codes = list(LANGUAGES.keys())
lang_names = list(LANGUAGES.values())

from_lang_var = StringVar(value='english')
to_lang_var = StringVar(value='bengali')

from_combo = ttk.Combobox(root, values=lang_names, textvariable=from_lang_var, state='readonly', width=30)
from_combo.place(x=50, y=80)
to_combo = ttk.Combobox(root, values=lang_names, textvariable=to_lang_var, state='readonly', width=30)
to_combo.place(x=310, y=80)

# Text input
Label(root, text="Enter text:", font=("Arial", 14), bg='#2C3E50', fg='white').place(x=50, y=130)
src_txt = Text(root, font=("Arial", 14), wrap=WORD)
src_txt.place(x=50, y=160, height=120, width=500)

# Text output
Label(root, text="Translated:", font=("Arial", 14), bg='#2C3E50', fg='white').place(x=50, y=300)
dest_txt = Text(root, font=("Arial", 14), wrap=WORD)
dest_txt.place(x=50, y=330, height=120, width=500)

# Translate function
def translate_text():
    translator = Translator()
    src = src_txt.get("1.0", END).strip()
    from_lang = lang_codes[lang_names.index(from_combo.get())]
    to_lang = lang_codes[lang_names.index(to_combo.get())]
    
    if src:
        try:
            translated = translator.translate(src, src=from_lang, dest=to_lang)
            dest_txt.delete("1.0", END)
            dest_txt.insert(END, translated.text)
        except Exception as e:
            dest_txt.delete("1.0", END)
            dest_txt.insert(END, "Error: " + str(e))

# Translate button
btn = Button(root, text="Translate", command=translate_text, font=("Arial", 14, "bold"), bg='#1ABC9C', fg='white')
btn.place(x=240, y=470, height=40, width=120)

root.mainloop()
