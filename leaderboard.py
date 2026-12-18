from constants import TOP_SCORES_COUNT


def enregistrer_score(db, score):
    db.scores.insert_one(score)


def get_sorted_scores(list_scores):
    return sorted(list_scores, key=lambda x: x["waves"], reverse=True)


def afficher_scores(scores):
    for score in scores:
        print(f"{score['player_name']} : {score['waves']}")
    input("Appuyez sur Entrée pour continuer...")


def get_top_scores(list_scores):
    scores = get_sorted_scores(list_scores)
    return scores[:TOP_SCORES_COUNT]


def get_score_db(db):
    return list(db.scores.find())


def afficher_leaderboard(db):
    scores_db = get_score_db(db)
    scores = get_top_scores(scores_db)
    afficher_scores(scores)


def afficher_leaderboard_joueur(db, player):
    scores_db = get_score_db(db)
    scores_db.append(player)
    scores = get_top_scores(scores_db)
    afficher_scores(scores)
