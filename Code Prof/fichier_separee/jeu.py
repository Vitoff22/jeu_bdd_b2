import random
from constantes import TEAM_SIZE, TOP_SCORES_COUNT
from interface import *
from interface import afficher_scores


class Joueur:
	def __init__(self, name):
		self.name = name
		self.waves = 0
		self.actual_wave = 0

	def to_db_score(self):
		return {"player_name": self.name, "waves": self.waves}

#def recuperer_objets_dispo(db):
#   recuperer les objets de la base de données
#   retourner la liste des objets disponibles

#def choisir_un_objet(objets):
#   si tour 1 fini:
#		proposer au joueur de choisir un objet parmi recuprer_objets_dispo
#   	recuperer les objects dispo
#		afficher les choix disponibles avec un numéro
#   	print("Choisissez le numero de l'objet : ")
#   	demander au joueur de choisir un objet
#   	retourner l'objet choisi

#def ajouter_l_objet(equipe, objet):
#   pour un membre de l'equipe en vie:
#   ajouter l'objet de choisir_un_objet a un membre de l'equipe
#	ajouter les degats de l'objet à l'attaque du membre de l'equipe


# def choix_difficulte():
#     proposer un niveau de difficulte de 1 à 3
#     demander au joueur de choisir un niveau de difficulte
#     vérifier que le choix est entre 1 et 3
#     retourner le niveau de difficulte choisi


# def ajuster_difficulte(monstre, difficulte):
#     faire une copie de chaque monstres
#     si difficulte = 1:

#         ajuster les stats du monstre pour le rendre plus facile
#     si difficulte = 2:

#         ajouter 5 points de vie au monstre
#     si difficulte = 3:

#         ajouter 10 points de vie au monstre
#     retourner le monstre ajusté


# def ajuster_tous_les_monstres(monstres, difficulte):

#     créer une liste vide pour les monstres ajustés

#     pour chaque monstre dans monstres:
#         appeler ajuster_difficulte(monstre, difficulte)
#         ajouter le monstre ajusté à la liste

#     retourner la liste des monstres ajustés


# def preparer_difficulte(monstres):
#     appeler choix_difficulte()
#     appeler ajuster_tous_les_monstres(monstres, difficulte)

#     retourner la liste des monstres ameliorer

#def sauvgarder_partie(db, joueur, equipe):
#   creer un document de sauvegarde:
#   	le nom du joueur
#   	le score du joueur
#		la vague actuelle du joueur
#   	les membres de l'equipe avec leurs stats
#       la difficulte choisie
#   inserer le document de sauvegarde dans la collection "saves" de la base de données
#   afficher un message de confirmation de sauvegarde

#def relancer_partie(db):
#   demander au joueur son pseudo
#   recuperer les sauvegardes a partir du nom du joueur dans la collection "saves"
#   si aucune sauvegarde trouvée:
#       afficher un message d'erreur
#	et si le joueur a plusieurs sauvegardes:
#       demander au joueur de choisir une sauvegarde parmi les sauvegardes trouvées
#   retourner la sauvegarde choisie
#   sinon:
#       afficher les sauvegardes avec le score, la vague et la difficulte
#   retourner la sauvegarde choisie



def creer_joueur(db):
	nom_joueur = recuperer_nom_valide(db)

	return Joueur(nom_joueur)


def recuperer_nom_valide(db):
	while True:
		nom = input("Entrez le nom du joueur: ")
		nom = nom.strip()
		if est_nom_valide(nom, db):
			return nom
		print("Nom invalide ou déjà utilisé, veuillez réessayer.")


def est_nom_valide(nom, db):
	if len(nom) < 3 or len(nom) > 20:
		return False
	if not est_nom_unique(nom, db):
		return False
	return True


def est_nom_unique(nom, db):
	if db["scores"].find_one({"player_name": nom}):
		return False
	return True


def creer_equipe(db):
	persos_db = recuperer_persos_db(db)
	equipe = []
	while not est_equipe_complete(equipe):
		# afficher_equipe(equipe)
		persos_dispo = creer_liste_persos_dispo(persos_db, equipe)
		choix = get_perso_choice(persos_dispo)
		equipe.append(persos_dispo[choix - 1])
	return equipe


def creer_liste_persos_dispo(persos_db, equipe):
	persos_dispo = persos_db.copy()
	for perso in equipe:
		if perso in persos_dispo:
			persos_dispo.remove(perso)
	return persos_dispo


def est_equipe_complete(equipe):
	return len(equipe) >= TEAM_SIZE


def recuperer_persos_db(db):
	return list(db["characters"].find())


def recuperer_monstres_db(db):
	return list(db["monsters"].find())


def est_entite_en_vie(entite):
	return entite["hp"] > 0


def est_equipe_en_vie(equipe):
	for membre in equipe:
		if est_entite_en_vie(membre):
			return True
	return False


def selectionner_monstre_aleatoire(monstres):
	import random
	return random.choice(monstres)


def recuperer_membres_en_vie(equipe):
	membres_en_vie = []
	for membre in equipe:
		if est_entite_en_vie(membre):
			membres_en_vie.append(membre)
	return membres_en_vie


def equipe_attaque_monstre(membres_en_vie, monstre):
	evenements = []
	for membre in membres_en_vie:
		if est_entite_en_vie(monstre):
			evenements.append({"message": infliger_degats(membre, monstre),
			                  "team": copy_team(membres_en_vie), "monster": copy_entity(monstre)})
	return evenements


def choose_target_in_team(equipe):
	return random.choice(equipe)


def infliger_degats(atk, defn):
	degats = max(atk["atk"] - defn["def"], 1)
	defn["hp"] = max(defn["hp"] - degats, 0)
	return f"{atk['name']} inflige {degats} degats a {defn['name']}"


def copy_entity(entite):
	import copy
	return copy.deepcopy(entite)


def copy_team(equipe):
	return [copy_entity(membre) for membre in equipe]


def monstre_attaque_equipe(monstre, equipe):
	evenements = []
	if not est_entite_en_vie(monstre):
		return []
	membres_en_vie = recuperer_membres_en_vie(equipe)
	target = choose_target_in_team(membres_en_vie)
	evenements.append({"message": infliger_degats(monstre, target),
	                  "monster": copy_entity(monstre), "team": copy_team(equipe)})
	return evenements


def lancer_vague(joueur, equipe, monstre):
	while est_entite_en_vie(monstre) and est_equipe_en_vie(equipe):
# 		si le premier tour est terminé:
#     		appeler gerer_objet(db, equipe)
		# TODO: Affichage RICH*
		#afficher la vague actuelle
		#afficher les stats de l'equipe et des monstres
		#afficher la choisir_un_objet si premier tour fini
		evenements = []

		membres_en_vie = recuperer_membres_en_vie(equipe)

		evenements += equipe_attaque_monstre(membres_en_vie, monstre)
		evenements += monstre_attaque_equipe(monstre, equipe)

		afficher_evenements(joueur, evenements)

		# input("Appuyez sur Entrée pour continuer...")

	return est_equipe_en_vie(equipe)


def lancer_combat_a_mort(db, joueur, equipe):
	monstres = recuperer_monstres_db(db)
	joueur.actual_wave = 1
	while est_equipe_en_vie(equipe):
		monstre = copy_entity(selectionner_monstre_aleatoire(monstres))
		victoire = lancer_vague(joueur, equipe, monstre)
		if victoire:
			joueur.actual_wave += 1
	return joueur.actual_wave


def enregistrer_score(db, score):
	db.scores.insert_one(score)


def lancer_jeu(db):
	joueur = creer_joueur(db)

	while True:
		equipe = creer_equipe(db)
		waves = lancer_combat_a_mort(db, joueur, equipe)
		joueur.waves = waves
		afficher_score(joueur)
		afficher_leaderboard_joueur(db, joueur.to_db_score())
		if not replay():
			break
	enregistrer_score(db, joueur.to_db_score())


def get_sorted_scores(list_scores):
	scores = sorted(list_scores, key=lambda x: x["waves"], reverse=True)
	return scores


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
