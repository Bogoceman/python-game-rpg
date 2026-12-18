from menu import error_message_choice, get_valid_choice


TEAM_SIZE = 3


class Joueur:
    def __init__(self, name):
        self.name = name
        self.waves = 0
        self.actual_wave = 0

    def to_db_score(self):
        return {"player_name": self.name, "waves": self.waves}


def afficher_score(joueur):
    print(f"Score de {joueur.name}: {joueur.waves}")


def creer_joueur(db):
    nom_joueur = recuperer_nom_valide(db)
    return Joueur(nom_joueur)


def recuperer_nom_valide(db):
    while True:
        nom = input("Entrez le nom du joueur: ")
        nom = nom.strip()
        if est_nom_valide(nom, db):
            return nom
        print("Nom invalide ou déjà utilisé, veuillez réessayer.")


def est_nom_valide(nom, db):
    if len(nom) < 3 or len(nom) > 20:
        return False
    if not est_nom_unique(nom, db):
        return False
    return True


def est_nom_unique(nom, db):
    if db["scores"].find_one({"player_name": nom}):
        return False
    return True


def creer_equipe(db):
    persos_db = recuperer_persos_db(db)
    equipe = []
    while not est_equipe_complete(equipe):
        persos_dispo = creer_liste_persos_dispo(persos_db, equipe)
        choix = get_perso_choice(persos_dispo)
        equipe.append(persos_dispo[choix - 1])
    return equipe


def creer_liste_persos_dispo(persos_db, equipe):
    persos_dispo = persos_db.copy()
    for perso in equipe:
        if perso in persos_dispo:
            persos_dispo.remove(perso)
    return persos_dispo


def afficher_equipe(equipe):
    for i in range(TEAM_SIZE):
        if i < len(equipe):
            print(f"{i + 1}. {create_perso_message(equipe[i])}")
        else:
            print(f"{i + 1}. [Vide]")


def est_equipe_complete(equipe):
    return len(equipe) >= TEAM_SIZE


def recuperer_persos_db(db):
    return list(db["characters"].find())


def create_perso_message(perso):
    return f"{perso['name']} - ATK : {perso['ATK']} - HP : {perso['PV']} - DEF : {perso['DEF']}"


def create_persos_message(persos):
    return "Choisissez un perso parmi les suivants:"


def get_perso_choice(persos):
    message = create_persos_message(persos)
    persos_choice = [create_perso_message(perso) for perso in persos]
    return get_valid_choice(message, persos_choice, error_message_choice)
