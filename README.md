
# Google Translator GUI 🈁

A simple Python application using **Tkinter** and **googletrans** to translate text between languages with an interactive graphical user interface.

---

## 🚀 Features

- Choose source and target languages from dropdown menus  
- Input text in a scrollable textbox  
- Translate instantly with a button click  
- Modern, sleek UI with customizable themes  

---

## 🛠️ Installation & Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/subhadeepdutta12/google_translator.git
   cd google_translator
   ```

2. **Create and activate a virtual environment (optional but recommended)**

   ```bash
   python3 -m venv venv
   source venv/bin/activate   # macOS/Linux
   venv\Scripts\activate      # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:

   ```bash
   pip install googletrans==4.0.0-rc1
   ```

---

## 💻 Usage

Run the application:

```bash
python main.py
```

You will see a GUI window with:

- Dropdowns to select source and target languages  
- A text box to enter text  
- A "Translate" button to perform translation  
- An output text box showing the translated text

---

## 🧠 Example Code Base *(main.py)*

```python
from tkinter import *
from tkinter import ttk
from googletrans import Translator, LANGUAGES

def translate_text():
    translator = Translator()
    src = input_text.get("1.0", END).strip()
    src_lang = lang_codes[lang_names.index(from_combo.get())]
    dst_lang = lang_codes[lang_names.index(to_combo.get())]
    translated = translator.translate(src, src=src_lang, dest=dst_lang)
    output_text.delete("1.0", END)
    output_text.insert(END, translated.text)

root = Tk()
root.title("Google Translator")
root.geometry("600x600")
root.config(bg='#2C3E50')

lang_codes = list(LANGUAGES.keys())
lang_names = list(LANGUAGES.values())

from_combo = ttk.Combobox(root, values=lang_names, state='readonly', width=25)
from_combo.set('english')
from_combo.pack(pady=10)

to_combo = ttk.Combobox(root, values=lang_names, state='readonly', width=25)
to_combo.set('bengali')
to_combo.pack(pady=10)

input_text = Text(root, height=8, wrap=WORD, font=("Arial", 14))
input_text.pack(pady=10, padx=20)

Button(root, text="Translate", command=translate_text, bg='#1ABC9C', fg='white', font=("Arial", 14, "bold")).pack(pady=10)

output_text = Text(root, height=8, wrap=WORD, font=("Arial", 14))
output_text.pack(pady=10, padx=20)

root.mainloop()
```

---

## 📄 Requirements

See `requirements.txt`:

```
googletrans==4.0.0-rc1
```

---

## ⚠️ Notes

- The `googletrans` library relies on Google's private API and may occasionally face rate limits or require different service URLs. For more stability, you may switch to the official Google Cloud Translate API (requires API key).
- Network connection is required to translate.
- Translation accuracy depends on Google Translate support for languages.

---

## 🧩 Contribution

Contributions are welcome! Feel free to:

- Add support for voice input/output  
- Improve UI layout and responsiveness  
- Use official Google Translate API  
- Add testing and CI workflows  

Just fork the repo, make your changes, and submit a pull request.

---

## 📫 Contact

Created by **Subhadeep Dutta**.  
For feedback or collaboration: open an issue or submit a PR.  

---

## 📄 License

This project is available under the **MIT License**.
