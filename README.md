# Transfert thermique par conduction avec Python

**Module :** Programmation Orientée Objet (POO)  
**Université / spécialité :** USTHB / Physique énergétique  
**Année universitaire :** 2026/2027

**Réalisé par :** Boudali Lina  
**Matricule :** 222231660204

## Énoncé

On souhaite développer un programme en Python pour étudier le transfert thermique par conduction à travers un mur plan.

## Travail demandé

1. Créer une classe appelée `TransfertThermique`.
2. Définir un constructeur `__init__()` pour initialiser les attributs : épaisseur `e` (m), surface `S` (m²), conductivité thermique `λ` (W/(m.K)), température chaude `T1` (°C) et température froide `T2` (°C).
3. Définir une méthode `calculer_flux()` pour calculer le flux surfacique en W/m² : φ = λ (T1 - T2) / e
4. Définir une méthode `calculer_puissance()` pour calculer la puissance en W : P = φ × S
5. Définir une méthode `calculer_temperature()` pour calculer la température au milieu du mur en °C : Tm = (T1 + T2) / 2
6. Définir une méthode `afficher()` pour afficher les données et les résultats.
7. Créer une fonction `main()` pour saisir les informations, créer un objet de la classe et afficher les résultats.

## Exécution

`python transfert_de_chaleur.py`
