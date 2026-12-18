import copy
import random

from combat_display import afficher_evenements


def recuperer_monstres_db(db):
    return list(db["monsters"].find())


def est_entite_en_vie(entite):
    return entite["PV"] > 0


def est_equipe_en_vie(equipe):
    for membre in equipe:
        if est_entite_en_vie(membre):
            return True
    return False


def selectionner_monstre_aleatoire(monstres):
    return random.choice(monstres)


def recuperer_membres_en_vie(equipe):
    membres_en_vie = []
    for membre in equipe:
        if est_entite_en_vie(membre):
            membres_en_vie.append(membre)
    return membres_en_vie


def equipe_attaque_monstre(membres_en_vie, monstre, equipe=None):
    evenements = []
    etat_equipe = equipe if equipe is not None else membres_en_vie
    for membre in membres_en_vie:
        if est_entite_en_vie(monstre):
            evenements.append({
                "message": infliger_degats(membre, monstre),
                "team": copy_team(etat_equipe),
                "monster": copy_entity(monstre),
            })
    return evenements


def choose_target_in_team(equipe):
    return random.choice(equipe)


def infliger_degats(atk, defn):
    degats = max(atk["ATK"] - defn["DEF"], 1)
    defn["PV"] = max(defn["PV"] - degats, 0)
    return f"{atk['name']} inflige {degats} degats a {defn['name']}"


def copy_entity(entite):
    return copy.deepcopy(entite)


def copy_team(equipe):
    return [copy_entity(membre) for membre in equipe]


def monstre_attaque_equipe(monstre, equipe):
    evenements = []
    if not est_entite_en_vie(monstre):
        return []
    membres_en_vie = recuperer_membres_en_vie(equipe)
    target = choose_target_in_team(membres_en_vie)
    evenements.append({
        "message": infliger_degats(monstre, target),
        "monster": copy_entity(monstre),
        "team": copy_team(equipe),
    })
    return evenements


def lancer_vague(joueur, equipe, monstre):
    while est_entite_en_vie(monstre) and est_equipe_en_vie(equipe):
        evenements = []
        membres_en_vie = recuperer_membres_en_vie(equipe)
        evenements += equipe_attaque_monstre(membres_en_vie, monstre, equipe)
        evenements += monstre_attaque_equipe(monstre, equipe)
        afficher_evenements(joueur, evenements)

    return est_equipe_en_vie(equipe)
