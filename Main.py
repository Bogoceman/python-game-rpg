from database import close_db, connect_db
from game import lancer_jeu
from leaderboard import afficher_leaderboard
from menu import get_menu_choice


def lancer_processus(choice, db):
    if choice == 1:
        lancer_jeu(db)
    elif choice == 2:
        afficher_leaderboard(db)
    elif choice == 3:
        close_db()
        print("Fermeture du programme")
        raise SystemExit
    else:
        print("Choix invalide")

# une fois le jeu lancé proposer de créer une partie ou de la charger avec le pseudo
    # afficher les 2 choix (créer partie ou charger partie)
    # si le choix est 1 : 
        # lancer le jeu normalement (l'id de la sauvegarde sera le pseudo du joueur)
    # si le choix est 2 :
        # demander le pseudo du joueur
        # vérifier si la sauvegarde existe
            # si oui : charger la partie avec le fichier correspondant au pseudo du joueur
        # si non : afficher un message d'erreur et revenir au menu principal

def main():
    db = connect_db()
    while True:
        choice = get_menu_choice()
        lancer_processus(choice, db)


if __name__ == "__main__":
    main()
