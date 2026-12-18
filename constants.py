INTRO_SCRIPT = "Bienvenue dans Le Donjon Infernal. \nVous allez devoir vaincre des hordes d'ennemies à travers ce Donjon infinie"
GAME_CHOICE = "Que voulez vous faire ? \n1.Jouer \n2.Voir les scores \n3.quitter le jeu"
TOP_SCORES_COUNT = 3

CHARACTERS = {
	"Guerrier": {"ATK": 15, "DEF": 10, "PV": 100, "DEAD": False},
	"Mage": {"ATK": 20, "DEF": 5, "PV": 80, "DEAD": False},
	"Archer": {"ATK": 18, "DEF": 7, "PV": 90, "DEAD": False},
	"Voleur": {"ATK": 22, "DEF": 8, "PV": 85, "DEAD": False},
	"Paladin": {"ATK": 14, "DEF": 12, "PV": 110, "DEAD": False},
	"Sorcier": {"ATK": 25, "DEF": 3, "PV": 70, "DEAD": False},
	"Chevalier": {"ATK": 17, "DEF": 15, "PV": 120, "DEAD": False},
	"Moine": {"ATK": 19, "DEF": 9, "PV": 95, "DEAD": False},
	"Berserker": {"ATK": 23, "DEF": 6, "PV": 105, "DEAD": False},
	"Chasseur": {"ATK": 16, "DEF": 11, "PV": 100, "DEAD": False},
}

MONSTERS = [
	{"NOM":"Gobelin" ,"ATK": 10, "DEF": 2, "PV": 50, "DEAD": False},
	{"NOM":"Orc" ,"ATK": 20, "DEF": 4, "PV": 120, "DEAD": False},
	{"NOM":"Dragon" ,"ATK": 35, "DEF": 10, "PV": 300, "DEAD": False},
	{"NOM":"Zombie" ,"ATK": 12, "DEF": 3, "PV": 70, "DEAD": False},
	{"NOM":"Troll" ,"ATK": 25, "DEF": 8, "PV": 200, "DEAD": False},
	{"NOM":"Spectre" ,"ATK": 18, "DEF": 5, "PV": 100, "DEAD": False},
	{"NOM":"Golem" ,"ATK": 30, "DEF": 18, "PV": 250, "DEAD": False},
	{"NOM":"Vampire" ,"ATK": 22, "DEF": 6, "PV": 150, "DEAD": False},
	{"NOM":"Loup-garou", "ATK": 28, "DEF": 9, "PV": 180, "DEAD": False},
	{"NOM":"Squelette" ,"ATK": 15, "DEF": 4, "PV": 90, "DEAD": False},
]

ITEMS = [
	{"NOM": "Potion de soin", "description": "Soigne 50 PV", "effect_on": "PV", "value": 50},
	{"NOM": "Potion de force", "description": "Augmente l'attaque de 5", "effect_on": "ATK", "value": 5},
	{"NOM": "Potion de défense", "description": "Augmente la défense de 5", "effect_on": "DEF", "value": 5},
	{"NOM": "Potion de résurection", "description": "Resucite un personnage", "effect_on": "PV", "value": 100, "resurrect": True},
]

EQUIPEMENTS = [
	{"NOM": "Épée longue", "description": "Augmente l'attaque de 10", "effect_on": "ATK", "value": 10},
	{"NOM": "Bouclier en acier", "description": "Augmente la défense de 10", "effect_on": "DEF", "value": 10},
	{"NOM": "Armure en cuir", "description": "Augmente la défense de 5", "effect_on": "DEF", "value": 5},
]

CHOIX_MENU = {
    "Démarrer le jeu" : {"text" : "Démarrer le jeu"},
    "Leaderboard" : {"text" : "Leaderboard"},
    "Quitter" : {"text" : "Quitter"}
}