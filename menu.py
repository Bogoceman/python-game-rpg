import os


MENU = [
    "Lancer Jeu",
    "Afficher LeaderBoard",
    "Quitter",
]


def clear_console():
    os.system("cls" if os.name == "nt" else "clear")


def error_message_choice():
    print("Choix invalide, veuillez choisir une option valide")


def create_menu_message():
    return "Entrez votre choix: "


def get_valid_choice(message, options, error_message):
    clear_console()
    from InquirerPy import inquirer

    choice = inquirer.select(
        message=message,
        choices=options,
    ).execute()
    return options.index(choice) + 1


def is_valid(choice, options):
    if not choice.isdigit():
        return False

    choice = int(choice)

    if choice < 1 or choice > len(options):
        return False

    return True


def get_menu_choice():
    message = create_menu_message()
    return get_valid_choice(message, MENU, error_message_choice)

# fonction pour menu de combat (combat, equipement, inventaire)
    # affichage du menu
    # récupération du choix de l'utilisateur
    # si le choix est combat
        # lancer le combat
    # si le choix est objets
        # afficher les objets
    # si le choix est inventaire
        # afficher l'inventaire
    # passer au tour suivant
    
# fonction afficher l'equipement
    # afficher les objets de l'equipement leurs descriptions et leurs effets
    # récuperer le choix de l'utilisateur
    # si le choix est valide (si le personnage n'a pas déjà cet équipement)
        # récupérer l'objet choisi
        # l'utiliser choisis sur quel personnage de l'équipe l'equipper 
            # l'utilisateur choisit sur quel partie l'equiper     


# fonction afficher l'inventaire
    # afficher les objets de l'inventaire leurs descriptions et leurs effets
    # récuperer le choix de l'utilisateur
    # si le choix est valide
        # récupérer l'objet choisi
        # récuperer le personnage cible
        # appliquer l'effet de l'objet sur le personnage
        # retirer l'objet de l'inventaire
