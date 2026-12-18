import os

import pymongo


client = pymongo.MongoClient(os.getenv("MONGO_URL"))


def connect_db():
    return client["rpg_game"]


def close_db():
    client.close()
