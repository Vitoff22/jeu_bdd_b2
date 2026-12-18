from bdd import connect_db, close_db
from interface import get_menu_choice
from jeu import lancer_jeu, afficher_leaderboard


def main():
	db = connect_db()
	while True:
		choice = get_menu_choice()
		lancer_processus(choice, db)


def lancer_processus(choice, db):
	if choice == 1:
		lancer_jeu(db)
	elif choice == 2:
		afficher_leaderboard(db)
	elif choice == 3:
		close_db()
		print("Fermeture du programme")
		exit()
	elif choice == 4:
		# Ajouter la logique pour afficher les sauvegardes
		...
		
	else:
		print("Choix invalide")

main()