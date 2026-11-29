# Plan NEWWORLD (Projet SBT)

## 1. Objectif principal
Construire un prototype de monde virtuel modulaire et léger (**NEWWORLD**) sous le projet **SBT**, testable hors ligne sur `MAMAALPHA` (8 Go RAM, sans Docker) et prêt pour une synchronisation GitHub propre.

## 2. Contraintes techniques & matériel
- **Machine :** `MAMAALPHA` (Debian 13, 8 Go RAM) — privilégier Python (`venv`), SQLite et fichiers légers (JSON/GeoJSON/Markdown).
- **Règle stricte :** Aucun conteneur Docker ; garder la mémoire libre pour le rendu 3D et les scripts locaux.
- **Cloisonnement :** Séparer strictement **SBT / NEWWORLD** de `VIP-StBarth` et du serveur `Cinabre`.

## 3. Étapes de démarrage
- [ ] Définir l'univers, les règles et la carte de base de **NEWWORLD** dans `notes_newworld.md`.
- [ ] Créer une structure de dossiers simple (`data/`, `scripts/`, `assets/`).
- [ ] Écrire un premier script Python de test hors ligne dans `scripts/`.
- [ ] Sauvegarder chaque avancée avec un commit Git local (`main`).

## 4. Notes & idées en vrac
- Esthétique : contraste net (fond sombre, accents or / turquoise / nacre).
- Compatibilité future : export léger vers Web / Three.js ou Meta Quest 3S.
