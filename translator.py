# =======================================
# English to Nigerian Indigenous Languages
# ==================================================


# ==================================================
# ==================================================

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


# ==================================================
# PERSON 2: APPLICATION DISPLAY AND LANGUAGE LISTING
# ==================================================

def show_header():
    print("\n" + "*" * 55)
    print("          NIGERIAN MULTILINGUAL DICTIONARY")
    print("*" * 55)
    print("       English to Nigerian Indigenous Languages")
    print("       Hausa | Igbo | Efik | Tiv | Fulani")
    print("*" * 55)


def show_languages():
    print("\nSUPPORTED LANGUAGES")

    languages = list(next(iter(dictionary.values())).keys())

    for index, language in enumerate(languages, 1):
        print(f"{index}. {language}")

    return languages


# ==================================================
# PERSON 3: LANGUAGE SELECTION AND VALIDATION
# ==================================================

def choose_language():
    languages = show_languages()

    while True:
        selection = input("\nEnter language number: ").strip()

        if selection.isdigit():
            number = int(selection)

            if 1 <= number <= len(languages):
                selected_language = languages[number - 1]

                print(f"\nYou selected: {selected_language}")

                return selected_language

  

def search_translation(language):
    search = input("\nEnter English word: ").strip().lower()

    translation = dictionary.get(search)

    if translation:
        print("\n========== SEARCH RESULT ==========")
        print(f"English Word : {search.title()}")
        print(f"{language:13}: {translation[language]}")
        print("===================================")

    else:
        print("\nWord not found in the dictionary.")


def show_dictionary():
    print("\n========== WORD COLLECTION ==========")

    for index, word in enumerate(dictionary, 1):
        print(f"{index:2}. {word.title()}")

    print("=====================================")


def show_language_dictionary(language):
    print(f"\n========== {language.upper()} DICTIONARY ==========")

    for word, translations in dictionary.items():
        print(f"{word.title():15} : {translations[language]}")

    print("=" * 45)


def compare_languages():
    print("\n========== LANGUAGE COMPARISON ==========")

    word = input("Enter English word: ").strip().lower()

    if word in dictionary:
        print(f"\nTranslations of '{word.title()}':")

        for language, translation in dictionary[word].items():
            print(f"{language:12} : {translation}")

    else:
        print("\nThis word is not available.")

    print("=" * 45)



def run_dictionary():

    show_header()

    selected = choose_language()

    while True:

        print("\n" + "-" * 50)
        print(f"CURRENT LANGUAGE: {selected.upper()}")
        print("-" * 50)

        print("1. Search for a translation")
        print("2. View all English words")
        print("3. View complete language dictionary")
        print("4. Compare translations across languages")
        print("5. Select another language")
        print("6. Exit application")

        option = input("\nChoose an operation: ").strip()

        if option == "1":
            search_translation(selected)

        elif option == "2":
            show_dictionary()

        elif option == "3":
            show_language_dictionary(selected)

        elif option == "4":
            compare_languages()

        elif option == "5":
            selected = choose_language()

        elif option == "6":
            print("\nThank you for using Nigerian Multilingual Dictionary!")
            print("Application closed successfully.")
            break

        else:
            print("\nInvalid operation. Please try again.")


# ==================================================
# PROGRAM EXECUTION
# ==================================================

if __name__ == "__main__":
    run_dictionary()
