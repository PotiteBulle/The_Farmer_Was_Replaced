def ensure_ground(target):
	"""
	Force le sol à devenir du type voulu.
	On laboure tant que le type de sol ne correspond pas à la cible.
	Simple, volontairement sans logique cachée.
	"""
	while get_ground_type() != target:
		till()

def ensure_water(min_level):
	"""
	S'assure qu'il y a au moins `min_level` d'eau.
	On arrose uniquement si nécessaire et seulement si de l'eau est disponible.
	Aucune action inutile.
	"""

	# Pas assez d'eau → tentative d'arrosage
	if get_water() < min_level:
		# Sécurité : ne pas consommer si l'objet n'existe pas
		if num_items(Items.Water) > 0:
			use_item(Items.Water)

def iter_cost_pairs(cost):
	"""
	Transforme un coût "dict-like" du jeu en liste de paires (item, quantité).
	Cela évite de manipuler directement la structure interne du moteur.
	"""

	pairs = []
	# Aucun coût → rien à parcourir
	if cost is None:
		return pairs
	for item in cost:
		pairs.append((item, cost[item]))
	return pairs

def can_afford(entity_or_unlock, reserve_item, reserve_amount):
	"""
	Vérifie si l'on peut payer un coût sans toucher à une réserve critique.
	- entity_or_unlock : objet ou amélioration à acheter
	- reserve_item    : item à préserver (ou None)
	- reserve_amount  : quantité minimale à conserver
	"""

	cost = get_cost(entity_or_unlock)
	pairs = iter_cost_pairs(cost)
	for item, need in pairs:
		# Quantité à préserver pour cet item
		keep = 0
		if reserve_item is not None and item == reserve_item:
			keep = reserve_amount
		# Stock insuffisant → achat impossible
		if num_items(item) < (need + keep):
			return False
	# Tous les coûts sont couverts
	return True
