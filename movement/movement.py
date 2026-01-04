def back_to_start():
	"""
	Replace le Drone à l'origine (0, 0).
	On commence par corriger l'axe X, puis l'axe Y.
	Aucune logique complexe ici : on avance jusqu'à être bien aligné.
	"""

	# Revenir sur l'axe X
	while get_pos_x() != 0:
		move(West)
	# Revenir sur l'axe Y
	while get_pos_y() != 0:
		move(South)

def zigzag_xy(size, action):
	"""
	Parcourt une grille carrée en zigzag ligne par ligne.
	- size   : taille de la grille (size x size)
	- action : fonction exécutée à chaque case (x, y)

	Le zigzag permet d'éviter les allers-retours inutiles.
	"""

	# Sécurité : toujours partir d'une position proprement définie
	back_to_start()
	for y in range(size):
		for x in range(size):
			# Exécute l'action sur la case courante
			action(x, y)
			# Déplacement horizontal uniquement si ce n'est pas la dernière colonne
			if x < size - 1:
				# Ligne paire → gauche vers droite
				if y % 2 == 0:
					move(East)
				# Ligne impaire → droite vers gauche
				else:
					move(West)
		# Passage à la ligne suivante si ce n'est pas la dernière
		if y < size - 1:
			move(North)
	# Retour propre à l'origine une fois le parcours terminé
	back_to_start()
