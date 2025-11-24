import math


class HashTable:
    def __init__(self, initial_capacity=16, load_factor_threshold=0.75):
        self.capacity = initial_capacity
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        self.load_factor_threshold = load_factor_threshold

    def _hash(self, key):
        return hash(key) % self.capacity

    def _insert_no_resize(self, key, value):
        """
        Insère (key, value) sans déclencher de redimensionnement.
        Retourne le coût de cette insertion seule.
        """
        cost = 0

        index = self._hash(key)
        cost += 1

        bucket = self.buckets[index]

        # Vérifier si la clé existe déjà -> on remplace la valeur
        for i, (k, v) in enumerate(bucket):
            cost += 1  # comparaison de clé
            if k == key:
                bucket[i] = (key, value)
                cost += 1  # écriture
                return cost  # pas de changement de taille

        # Sinon, on ajoute un nouvel élément
        bucket.append((key, value))
        cost += 1  # écriture (append)
        self.size += 1

        return cost

    # Méthode publique insert (avec redimensionnement)
    def insert(self, key, value):
        """
        Insère (key, value) et déclenche éventuellement un redimensionnement.
        Retourne le coût total (insertion + éventuel redimensionnement).
        """
        total_cost = 0

        # On commence par insérer sans redimensionnement
        cost_insert = self._insert_no_resize(key, value)
        total_cost += cost_insert

        # Vérifier le facteur de charge
        load_factor = self.size / self.capacity

        if load_factor > self.load_factor_threshold:
            # Redimensionnement nécessaire
            resize_cost = self._resize()
            total_cost += resize_cost

        return total_cost

    # Méthode interne de redimensionnement
    def _resize(self):
        """
        Double la taille du tableau, réinsère tous les éléments.
        Retourne le coût total des opérations de redimensionnement.
        """
        old_buckets = self.buckets
        old_capacity = self.capacity

        # Créer un nouveau tableau plus grand
        self.capacity = old_capacity * 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0  # la taille va être recomptée via _insert_no_resize

        cost = 0
        cost += 1  # on compte 1 pour l’allocation du nouveau tableau (approx)

        # Réinsertion de tous les éléments
        for bucket in old_buckets:
            for (k, v) in bucket:
                # Chaque réinsertion a son propre coût
                cost += self._insert_no_resize(k, v)

        return cost
