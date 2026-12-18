import os
from time import sleep
from rich.console import Console
from rich.panel import Panel
from rich.columns import Columns
from rich.align import Align
from constantes import TEAM_SIZE

console = Console()
MENU = ["Lancer Jeu", "Afficher LeaderBoard", "Afficher Sauvegardes", "Quitter"]


def afficher_score(joueur):
	print(f"Score de {joueur.name}: {joueur.waves}")


def afficher_equipe(equipe):
	for i in range(TEAM_SIZE):
		if i < len(equipe):
			print(f"{i + 1}. {create_perso_message(equipe[i])}")
		else:
			print(f"{i + 1}. [Vide]")


def create_perso_message(perso):
	return f"{perso['name']} - ATK : {perso['atk']} - HP : {perso['hp']} - DEF : {perso['def']}"


def create_persos_message(persos):
	message = "Choisissez un perso parmi les suivants:"
	return message


def get_perso_choice(persos):
	message = create_persos_message(persos)
	persos_choice = [create_perso_message(perso) for perso in persos]
	choice = get_valid_choice(message, persos_choice, error_message_choice)
	return choice


def creer_titre_tour(player):
	Title = f"Tour de {player.name} - Vague {player.actual_wave}"
	en_tete = Panel(
		Align.center(Title, style=f"bold blue"),
		border_style="blue"
	)
	return en_tete


def creer_text_equipe(equipe):
	return "\n".join([f"{membre['name']} - HP: {membre['hp']}" for membre in equipe])


def creer_team_panel(equipe):
	text_equipe = creer_text_equipe(equipe)
	col_team = Panel(text_equipe, title="🟢 Equipe",
	                 border_style="green", expand=True)
	return col_team


def creer_text_monstre(monstre):
	return f"{monstre['name']} - HP: {monstre['hp']}"


def creer_monstre_panel(monstre):
	text_monstre = creer_text_monstre(monstre)
	col_monstre = Panel(text_monstre, title="🔴 Monstre",
	                    border_style="red", expand=True)
	return col_monstre


def creer_infos_panel(evenement):
	message = evenement["message"]
	panel = Panel(message, title="Infos", border_style="yellow", expand=True)
	return panel


def afficher_evenements(player, evenements):
	titre_tour = creer_titre_tour(player)
	for evenement in evenements:
		clear_console()

		team = creer_team_panel(evenement["team"])
		monster = creer_monstre_panel(evenement["monster"])
		infos = creer_infos_panel(evenement)
		console.print(titre_tour)
		console.print(Columns([team, infos, monster]))

		sleep(0.01)


def replay():
	choice = get_valid_choice("Voulez-vous rejouer ?",
                           ["1. Oui", "2. Non"], error_message_choice)
	return choice == 1


def clear_console():
    # 'nt' correspond à Windows, 'posix' correspond à Linux et macOS
    os.system('cls' if os.name == 'nt' else 'clear')


def error_message_choice():
	print("Choix invalide, veuillez choisir une option valide")


def create_menu_message():
	message = "Entrez votre choix: "
	return message


def get_valid_choice(message, options, error_message):
	clear_console()
	from InquirerPy import inquirer
	choice = inquirer.select(
		message=message,
		choices=options,
	).execute()
	return options.index(choice) + 1


def is_valid(choice, options):

	if not choice.isdigit():
		return False

	choice = int(choice)

	if choice < 1 or choice > len(options):
		return False

	return True


def get_menu_choice():
	message = create_menu_message()
	choice = get_valid_choice(message, MENU, error_message_choice)
	return choice


def afficher_scores(scores):
	for score in scores:
		print(f"{score['player_name']} : {score['waves']}")
	sleep(3)

#def afficher sauvegardes(saves):
def afficher_saves(saves):
#   demander au joueur son pseudo
	player_name = input("Entrez votre nom de joueur: ")
#   recuperer les sauvegardes a partir du nom du joueur dans la collection "saves"
	player_saves = [save for save in saves if save['player_name'] == player_name]
#   afficher les sauvegardes avec le score, la vague et la difficulte
	print(f"Sauvegardes pour le joueur {player_name}:")
#   fait une boucle pour afficher les sauvegardes
	for save in player_saves:
#       print le score 
		print(f"Score: {save['score']}")
#       print la vague
		print(f"Vague: {save['wave']}")
# 		print la difficulte
		print(f"Difficulté: {save['difficulty']}")