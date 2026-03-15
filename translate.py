import tkinter as tk
from tkinter import ttk

# Predefined vocabulary for translation between Portuguese and English
vocabularies = [
    {"pt": "eu", "en": "I"},
    {"pt": "você", "en": "you"},
    {"pt": "ele", "en": "he"},
    {"pt": "ela", "en": "she"},
    {"pt": "nós", "en": "we"},
    {"pt": "eles", "en": "they"},
    {"pt": "bom", "en": "good"},
    {"pt": "dia", "en": "day"},
    {"pt": "amigo", "en": "friend"},
    {"pt": "casa", "en": "house"},
    {"pt": "carro", "en": "car"},
    {"pt": "ola", "en": "hello"},
    {"pt": "Amor", "en": "love"},
    {"pt": "Felicidade", "en": "Happiness"},
    {"pt": "Sorrir", "en": "Smile"},
    {"pt": "Obrigado", "en": "Thank you"},
    {"pt": "Adeus", "en": "Goodbye"}
   

]

# Function to create a translation dictionary from the list
def create_translation_dict(vocab_list):
    translation_dict = {}
    for entry in vocab_list:
        pt_word = entry["pt"]
        en_word = entry["en"]
        translation_dict[pt_word] = {"pt": pt_word, "en": en_word}
        translation_dict[en_word] = {"pt": pt_word, "en": en_word}
    return translation_dict

# Create the translation dictionary
translation_dict = create_translation_dict(vocabularies)

# Function to translate text based on selected languages
def translate_text():
    source_text = source_entry.get().lower().strip()
    source_lang = lang_codes[source_lang_combo.get()]
    target_lang = lang_codes[target_lang_combo.get()]

    # Split the input text into words
    words = source_text.split()

    translated_words = []
    for word in words:
        # Translate each word if it exists in the dictionary
        translation = translation_dict.get(word, {}).get(target_lang, word)
        translated_words.append(translation)

    # Join the translated words into a sentence
    translated_text = ' '.join(translated_words)

    # Display the translation
    translated_entry.config(state='normal')
    translated_entry.delete(0, tk.END)
    translated_entry.insert(0, translated_text)
    translated_entry.config(state='readonly')

# Create the main application window
root = tk.Tk()
root.title("Custom Translate Application")

# Set the window size and background color
root.geometry("500x400")
root.configure(bg="white")

# Language code mapping for combo box selection
lang_codes = {
    "Portuguese": "pt",
    "English": "en"
}

# Create the first table for entering text to translate
source_label = tk.Label(root, text="Enter the text to translate:", bg="white", font=('Arial', 12))
source_label.pack(pady=10)

source_entry = tk.Entry(root, width=40, font=('Arial', 12))
source_entry.pack(pady=5)

# Dropdown for choosing translation direction
direction_label = tk.Label(root, text="Translation Direction:", bg="white", font=('Arial', 12))
direction_label.pack(pady=5)

direction_combo = ttk.Combobox(root, values=["Portuguese to English", "English to Portuguese"], state="readonly", font=('Arial', 12))
direction_combo.pack(pady=5)
direction_combo.set("Portuguese to English")

# Dropdown for choosing source and target languages
source_lang_label = tk.Label(root, text="Source Language:", bg="white", font=('Arial', 12))
source_lang_label.pack(pady=5)

source_lang_combo = ttk.Combobox(root, values=list(lang_codes.keys()), state="readonly", font=('Arial', 12))
source_lang_combo.pack(pady=5)

target_lang_label = tk.Label(root, text="Target Language:", bg="white", font=('Arial', 12))
target_lang_label.pack(pady=5)

target_lang_combo = ttk.Combobox(root, values=list(lang_codes.keys()), state="readonly", font=('Arial', 12))
target_lang_combo.pack(pady=5)

# Set initial languages based on default direction
def update_languages(*args):
    direction = direction_combo.get()
    if direction == "Portuguese to English":
        source_lang_combo.set("Portuguese")
        target_lang_combo.set("English")
    else:
        source_lang_combo.set("English")
        target_lang_combo.set("Portuguese")

direction_combo.bind("<<ComboboxSelected>>", update_languages)
update_languages()  # Set initial languages based on default direction

# Button to perform the translation
translate_button = tk.Button(root, text="Translate", command=translate_text, font=('Arial', 12))
translate_button.pack(pady=10)

# Create the second table for showing the translated text
translated_label = tk.Label(root, text="Translated text:", bg="white", font=('Arial', 12))
translated_label.pack(pady=10)

translated_entry = tk.Entry(root, width=40, font=('Arial', 12), state='readonly')
translated_entry.pack(pady=5)

# Run the application
root.mainloop()