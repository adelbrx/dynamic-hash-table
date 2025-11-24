# TP – Complexité Amortie : Table de Hachage Dynamique

Ce projet contient l’implémentation d’une table de hachage dynamique avec mesure du coût d’insertion, ainsi qu’un script d’expérimentation permettant de visualiser la différence entre :

- la complexité en **pire cas** (O(N)),
- la complexité **amortie** (O(1)).

---

## 📂 Structure du projet

TP-Complexite-Amortie/
│
├── hashtable.py # Implémentation de la HashTable dynamique
├── experiment.py # Expérimentation + génération du graphique
├── rapport.md # Rapport complet du TP
├── graph_cout_insertion.png # Graphique généré
└── README.md # Documentation du projet

---

## ▶️ Exécution

### 1. Installer les dépendances

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install matplotlib
