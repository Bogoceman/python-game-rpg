from pymongo import MongoClient
from constants import ITEMS, MONSTERS, CHARACTERS, EQUIPEMENTS
from variable import score, player_name

client = MongoClient("mongodb://localhost:27017/")
db = client["rpg_game"]
collectionMonsters = db["monsters"]
collectionCharacters = db["characters"]
collectionPlayers = db["players"]
collectionItems = db["items"]
collectionEquipements = db["equipments"]

if __name__ == "__main__":
    collectionCharacters.insert_many([{"name": name, **stats} for name, stats in CHARACTERS.items()])
    collectionMonsters.insert_many([
        {"name": monster["NOM"], **{key: value for key, value in monster.items() if key != "NOM"}}
        for monster in MONSTERS
    ])
    collectionItems.insert_many([
        {"name": item["NOM"], **{key: value for key, value in item.items() if key != "NOM"}}
        for item in ITEMS
    ])
    collectionEquipements.insert_many([
        {"name": equipment["NOM"], **{key: value for key, value in equipment.items() if key != "NOM"}}
        for equipment in EQUIPEMENTS
    ])