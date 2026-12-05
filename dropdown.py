import tkinter as tk
from tkinter import ttk, messagebox

dictionary = {
    "mother": {
        "Hausa": "Uwa",
        "Igbo": "Nne",
        "Efik": "Eka",
        "Tiv": "Mama",
        "Fulani": "Inna"
    },
    "father": {
        "Hausa": "Uba",
        "Igbo": "Nna",
        "Efik": "Ete",
        "Tiv": "Tate",
        "Fulani": "Baaba"
    },
    "child": {
        "Hausa": "Yaro",
        "Igbo": "Nwa",
        "Efik": "Eyen",
        "Tiv": "Wan",
        "Fulani": "Paykun"
    },
    "friend": {
        "Hausa": "Aboki",
        "Igbo": "Enyi",
        "Efik": "Ufan",
        "Tiv": "Or u",
        "Fulani": "Sodda"
    },
    "school": {
        "Hausa": "Makaranta",
        "Igbo": "Ụlọ akwụkwọ",
        "Efik": "Ufok nwed",
        "Tiv": "Ikyav",
        "Fulani": "Janngirde"
    },
    "book": {
        "Hausa": "Littafi",
        "Igbo": "Akwụkwọ",
        "Efik": "Nwed",
        "Tiv": "Ikyav",
        "Fulani": "Deftere"
    },
    "food": {
        "Hausa": "Abinci",
        "Igbo": "Nri",
        "Efik": "Udara",
        "Tiv": "Mba",
        "Fulani": "Ñaamri"
    },
    "water": {
        "Hausa": "Ruwa",
        "Igbo": "Mmiri",
        "Efik": "Edim",
        "Tiv": "Mbee",
        "Fulani": "Ndiyam"
    },
    "house": {
        "Hausa": "Gida",
        "Igbo": "Ụlọ",
        "Efik": "Ufok",
        "Tiv": "Ityo",
        "Fulani": "Suudu"
    },
    "village": {
        "Hausa": "Ƙauye",
        "Igbo": "Obodo",
        "Efik": "Obio",
        "Tiv": "Mba",
        "Fulani": "Wuro"
    },
    "king": {
        "Hausa": "Sarki",
        "Igbo": "Eze",
        "Efik": "Obong",
        "Tiv": "Tor",
        "Fulani": "Laamɗo"
    },
    "queen": {
        "Hausa": "Sarauniya",
        "Igbo": "Eze nwanyị",
        "Efik": "Obonganwan",
        "Tiv": "Tor u nan",
        "Fulani": "Rewɓe laamɗo"
    },
    "woman": {
        "Hausa": "Mace",
        "Igbo": "Nwanyị",
        "Efik": "N̄wan",
        "Tiv": "Kwase",
        "Fulani": "Debbo"
    },
    "man": {
        "Hausa": "Namiji",
        "Igbo": "Nwoke",
        "Efik": "Eren",
        "Tiv": "Or",
        "Fulani": "Gorko"
    },
    "hand": {
        "Hausa": "Hannu",
        "Igbo": "Aka",
        "Efik": "Ubok",
        "Tiv": "Akem",
        "Fulani": "Jungo"
    },
    "eye": {
        "Hausa": "Ido",
        "Igbo": "Anya",
        "Efik": "Enyin",
        "Tiv": "Ishima",
        "Fulani": "Gite"
    },
    "heart": {
        "Hausa": "Zuciya",
        "Igbo": "Obi",
        "Efik": "Esit",
        "Tiv": "Ishima",
        "Fulani": "Yiɗde"
    },
    "love": {
        "Hausa": "Ƙauna",
        "Igbo": "Ịhụnanya",
        "Efik": "Ifụn̄",
        "Tiv": "Dooshima",
        "Fulani": "Yidde"
    },
    "wisdom": {
        "Hausa": "Hikima",
        "Igbo": "Amamihe",
        "Efik": "Mfiọk",
        "Tiv": "Ishima",
        "Fulani": "Hakkille"
    },
    "strength": {
        "Hausa": "Ƙarfi",
        "Igbo": "Ike",
        "Efik": "Ikọk",
        "Tiv": "Aondo",
        "Fulani": "Sembe"
    }
}

window = tk.Tk()

window.title("Nigerian Multilingual Dictionary")
window.geometry("500x500")
window.resizable(False, False)

window.configure(bg="#f0f4f8")

heading = tk.Label(
    window,
    text="Nigerian Multilingual Dictionary",
    font=("Arial", 18, "bold"),
    bg="#f0f4f8",
    fg="#17365D"
)

heading.pack(pady=20)

subtitle = tk.Label(
    window,
    text="English to Nigerian Indigenous Languages",
    font=("Arial", 10),
    bg="#f0f4f8"
)

subtitle.pack(pady=5)

language_label = tk.Label(
    window,
    text="Select Target Language:",
    font=("Arial", 11, "bold"),
    bg="#f0f4f8"
)

language_label.pack(pady=10)

languages = []

for word in dictionary:
    for language in dictionary[word]:
        if language not in languages:
            languages.append(language)

language_box = ttk.Combobox(
    window,
    values=languages,
    state="readonly",
    font=("Arial", 11),
    width=25
)

language_box.pack(pady=5)

language_box.set("Select Language")

word_label = tk.Label(
    window,
    text="Enter English Word:",
    font=("Arial", 11, "bold"),
    bg="#f0f4f8"
)

word_label.pack(pady=15)

word_entry = tk.Entry(
    window,
    font=("Arial", 12),
    width=30,
    justify="center"
)

word_entry.pack(pady=5)

def translate_word():

    word = word_entry.get().strip().lower()

    language = language_box.get()

    if not language or language == "Select Language":
        messagebox.showwarning(
            "Missing Language",
            "Please select a language."
        )
        return

    if not word:
        messagebox.showwarning(
            "Missing Word",
            "Please enter an English word."
        )
        return

    for english_word, translations in dictionary.items():

        if english_word == word:

            translation = translations[language]

            result_label.config(
                text=f"{english_word.title()} = {translation}",
                fg="#16803c"
            )

            return

    result_label.config(
        text="Word not found in dictionary.",
        fg="red"
    )




translate_button = tk.Button(
    window,
    text="TRANSLATE",
    command=translate_word,
    font=("Arial", 11, "bold"),
    bg="#17365D",
    fg="white",
    width=20,
    pady=8,
    cursor="hand2"
)

translate_button.pack(pady=20)

result_label = tk.Label(
    window,
    text="Translation will appear here",
    font=("Arial", 14, "bold"),
    bg="#f0f4f8",
    fg="#555555"
)

result_label.pack(pady=15)

def show_words():

    word_list = "AVAILABLE ENGLISH WORDS\n\n"

    for index, word in enumerate(dictionary, start=1):
        word_list += f"{index}. {word.title()}\n"

    messagebox.showinfo(
        "Dictionary Words",
        word_list
    )

words_button = tk.Button(
    window,
    text="View All English Words",
    command=show_words,
    font=("Arial", 10),
    width=25
)

words_button.pack(pady=5)

window.mainloop()







