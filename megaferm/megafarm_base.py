def go_start():
	"""
	Ramène le personnage à l'origine (0, 0).
	On corrige d'abord l'axe X, puis l'axe Y.
	Comportement volontairement simple et déterministe.
	"""

	# Revenir sur l'axe horizontal
	while get_pos_x() != 0:
		move(West)
	# Revenir sur l'axe vertical
	while get_pos_y() != 0:
		move(South)

def make_worker(start_row, row_count, tick_func):
	"""
	Crée une fonction worker dédiée à un segment de lignes.
	Chaque worker parcourt ses lignes en zigzag et exécute tick_func à chaque case.

	- start_row : ligne de départ attribuée au worker
	- row_count : nombre de lignes à traiter
	- tick_func : logique exécutée sur chaque tuile
	"""

	def worker():
		size = get_world_size()
		# Placement initial sur la bonne ligne
		go_start()
		for _ in range(start_row):
			move(North)

		# Direction initiale : gauche → droite
		go_east = True
		for r in range(row_count):
			# Parcours complet de la ligne
			for x in range(size):
				tick_func()
				# Déplacement horizontal tant qu'on n'est pas en bout de ligne
				if x < size - 1:
					if go_east:
						move(East)
					else:
						move(West)
			# Passage à la ligne suivante
			if r < row_count - 1:
				move(North)
				# Inversion du sens pour le zigzag
				go_east = not go_east
	return worker

def run_megafarm(tick_func):
	"""
	Lance la ferme en mode parallèle.
	La grille est découpée en segments de lignes, répartis entre les drones.
	Si un drone ne peut pas être lancé, le worker s'exécute localement.
	"""

	while True:
		size = get_world_size()
		drones = max_drones()
		# Répartition équitable des lignes
		rows_per = size // drones
		rem = size % drones

		handles = []
		current = 0

		for i in range(drones):
			rows = rows_per
			# Les premiers drones prennent une ligne supplémentaire si besoin
			if i < rem:
				rows += 1
			# Aucun travail à attribuer
			if rows <= 0:
				continue
			worker = make_worker(current, rows, tick_func)
			handle = spawn_drone(worker)
			if handle:
				handles.append(handle)
			else:
				# Fallback : exécution locale si le drone échoue
				worker()
			current += rows
		# Attente de la fin de tous les drones
		for h in handles:
			wait_for(h)
