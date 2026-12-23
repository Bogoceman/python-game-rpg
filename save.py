import os

SAVE_DIR = os.path.join(os.path.dirname(__file__), "save_data")

# faire le système de sauvegarde pour charger une partie (sauvegarde a partir du pseudo du joueur, de l'équipe du monstre actuel, de la vague ...)
def test_save(name):
    os.makedirs(SAVE_DIR, exist_ok=True)
    save_path = os.path.join(SAVE_DIR, f"{name}.json")
    # si le fichier de sauvegarde existe pas 
    if not os.path.exists(save_path):
        # le créer le fichier de sauvegarde
        with open(save_path, "w") as f:
            f.write("{}")
    # sinon
    else:
        # le returner dans une variable
        with open(save_path, "r") as f:
            data = f.read()
        return data
 
 
 
        
        
# sauvegarder la partie du joueur pour la charger plus tard a la demande
def save_game(player_name, team, current_monster, current_wave):
    ...
    # récupérer le pseudo du joueur, l'équipe du joueur,ses objets, le monstre actuel, la vague actuelle et les sauvegarder dans un fichier de sauvegarde
    # utiliser le pseudo du joueur comme nom de fichier pour la sauvegarde
    # rentrer les informations dans le fichier de sauvegarde
    