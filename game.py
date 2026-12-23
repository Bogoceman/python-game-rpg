from combat import (
    est_equipe_en_vie,
    lancer_vague,
    recuperer_monstres_db,
    selectionner_monstre_aleatoire,
)
from leaderboard import (
    afficher_leaderboard_joueur,
    enregistrer_score,
)
from menu import error_message_choice, get_valid_choice
from player import afficher_score, creer_equipe, creer_joueur
from save import test_save


def lancer_combat_a_mort(db, joueur, equipe):
    monstres = recuperer_monstres_db(db)
    joueur.actual_wave = 1
    while est_equipe_en_vie(equipe):
        monstre = selectionner_monstre_aleatoire(monstres)
        victoire = lancer_vague(joueur, equipe, monstre)
        if victoire:
            joueur.actual_wave += 1
    return joueur.actual_wave


def lancer_jeu(db):
    joueur = creer_joueur(db)
    test_save(joueur.name)

    while True:
        equipe = creer_equipe(db)
        waves = lancer_combat_a_mort(db, joueur, equipe)
        joueur.waves = waves
        afficher_score(joueur)
        afficher_leaderboard_joueur(db, joueur.to_db_score())
        if not replay():
            break
    enregistrer_score(db, joueur.to_db_score())


def replay():
    choice = get_valid_choice(
        "Voulez-vous rejouer ?",
        ["1. Oui", "2. Non"],
        error_message_choice,
    )
    return choice == 1
