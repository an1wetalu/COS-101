# ==================================================
# NIGERIAN MULTILINGUAL DICTIONARY
# GROUP PROJECT - FIVE MEMBERS
# English to Nigerian Indigenous Languages
# ==================================================


# ==================================================
# PERSON 1: DICTIONARY AND DATA MANAGEMENT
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

        print("Invalid choice. Please select a valid option")
