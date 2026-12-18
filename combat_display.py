from rich.align import Align
from rich.columns import Columns
from rich.console import Console
from rich.panel import Panel

from menu import clear_console


console = Console()


def creer_titre_tour(player):
    title = f"Tour de {player.name} - Vague {player.actual_wave}"
    return Panel(
        Align.center(title, style="bold blue"),
        border_style="blue",
    )


def creer_text_equipe(equipe):
    return "\n".join([f"{membre['name']} - HP: {membre['PV']}" for membre in equipe])


def creer_team_panel(equipe):
    text_equipe = creer_text_equipe(equipe)
    return Panel(text_equipe, title="🟢 Equipe", border_style="green", expand=True)


def creer_text_monstre(monstre):
    return f"{monstre['name']} - HP: {monstre['PV']}"


def creer_monstre_panel(monstre):
    text_monstre = creer_text_monstre(monstre)
    return Panel(text_monstre, title="🔴 Monstre", border_style="red", expand=True)


def creer_infos_panel(evenement):
    message = evenement["message"]
    return Panel(message, title="Infos", border_style="yellow", expand=True)


def afficher_evenements(player, evenements):
    titre_tour = creer_titre_tour(player)
    for evenement in evenements:
        clear_console()

        team = creer_team_panel(evenement["team"])
        monster = creer_monstre_panel(evenement["monster"])
        infos = creer_infos_panel(evenement)
        console.print(titre_tour)
        console.print(Columns([team, infos, monster]))

        input("Appuyez sur Entrée pour continuer...")
