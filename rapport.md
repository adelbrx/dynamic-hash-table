# TP – Complexité Amortie de l’Insertion dans une Table de Hachage Dynamique

## 1. Introduction

L’objectif de ce TP est d’étudier la différence entre la complexité amortie et la complexité en pire cas dans le cadre de l’insertion dans une table de hachage dynamique, c’est-à-dire une structure capable d’augmenter sa capacité automatiquement lorsque le facteur de charge devient trop élevé.

Les tables de hachage offrent en moyenne un temps d’accès O(1), mais peuvent connaître ponctuellement des opérations très coûteuses lors des phases de redimensionnement. Le but est donc d’observer expérimentalement ce phénomène et d’expliquer pourquoi, malgré ces pics de coût, la complexité amortie reste constante.

---

## 2. Implémentation

Nous avons implémenté une structure `HashTable` en Python utilisant :

- un tableau de listes chaînées (chaînage séparé) pour gérer les collisions,
- une fonction de hachage simple : `hash(key) % capacity`,
- un seuil de facteur de charge de 0.75,
- un redimensionnement par doublement de la capacité.

Chaque insertion retourne un coût représentant approximativement :

- le calcul du hachage,
- les comparaisons dans la liste chaînée,
- les opérations d’écriture,
- et, lorsqu’il se produit, le coût complet du redimensionnement.

Le pire cas pour une insertion atteint O(N) lors d’un redimensionnement.

---

## 3. Expérimentation

Nous avons inséré entre 50 000 et 100 000 clés aléatoires dans la table.  
À chaque insertion, nous avons enregistré :

- le coût de l’opération,
- les pics de coût correspondant aux redimensionnements,
- le coût moyen final.

Un graphique représentant le coût de chaque insertion a ensuite été généré.

Exemple de graphique :

![Graphique des coûts](graph_cout_insertion.png)

---

## 4. Analyse des résultats

### 4.1 Observations

Le graphique montre :

- une majorité d’insertion de coût très faible (environ 1 à 3 opérations),
- des pics apparaissant régulièrement : chaque pic correspond à un redimensionnement.

Ces pics sont de plus en plus espacés, car la capacité de la table augmente de manière exponentielle (×2 à chaque fois).

---

### 4.2 Complexité en pire cas

Lorsqu’un redimensionnement est déclenché :

- un nouveau tableau est alloué,
- tous les éléments existants sont réinsérés.

L’insertion qui déclenche ce redimensionnement a donc un coût proportionnel au nombre d’éléments N :  
➡️ **O(N)**.

---

### 4.3 Complexité amortie

Malgré ce coût ponctuel élevé, la complexité moyenne reste O(1).  
Intuition :

- Un redimensionnement coûte cher, mais il n’arrive pas souvent.
- Après un redimensionnement, il faut insérer environ 0.75 × capacité éléments avant le prochain.
- Si chaque insertion normale « paye » une petite fraction du coût du redimensionnement (méthode des crédits), on compense rapidement ce coût.

➡️ **Ainsi, la complexité amortie reste O(1).**

---

### 4.4 Influence des paramètres

- **Seuil de facteur de charge**
  - Seuil faible → plus de redimensionnements, mais moins coûteux.
  - Seuil élevé → moins de redimensionnements, mais chaînes plus longues.

- **Facteur de redimensionnement**
  - ×2 : équilibré, rend l'analyse amortie simple.
  - ×3 : pics plus rares mais plus violents.

---

## 5. Réflexion sur l’aide de l’IA

L’IA a permis :

- de clarifier la structure d’une table de hachage dynamique,
- de générer une implémentation propre,
- de produire un script d’expérimentation,
- de rédiger un rapport structuré.

Cependant, j’ai dû :

- ajuster les paramètres expérimentaux,
- vérifier que les données collectées étaient cohérentes,
- analyser personnellement les comportements observés.

---

## 6. Conclusion

Ce TP illustre clairement la différence entre :

- la **complexité en pire cas**, qui peut atteindre O(N) lors des redimensionnements,
- et la **complexité amortie**, qui reste O(1) en moyenne sur une longue séquence d’opérations.

Cette expérience permet de comprendre pourquoi les tables de hachage demeurent l’une des structures les plus efficaces pour les opérations d’insertion et de recherche.

