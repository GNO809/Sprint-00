# 📊 Analyseur de Logs (v2.0)

Système automatisé d'analyse de fichiers logs développé en Bash et Python. Version améliorée avec graphiques, CSV et détection d'anomalies.

## 🎯 Objectif

Ce projet a été réalisé dans le cadre du **Sprint 1** (et extensions) pour mettre en pratique :
- Scripting Bash avancé
- Algorithmique Python et Data Analysis
- Git et GitHub

## 📋 Fonctionnalités

### Fonctionnalités de base
- ✅ Lecture et analyse de fichiers logs
- ✅ Comptage des messages par niveau (INFO, WARNING, ERROR)
- ✅ Calcul de statistiques et pourcentages
- ✅ Génération de rapports texte

### Fonctionnalités avancées (Niveaux 1, 2, 3)
- 📊 **Graphiques** : Génération d'histogrammes des erreurs par heure (Matplotlib)
- 📈 **Export CSV** : Sauvegarde des statistiques au format CSV
- 🔍 **Détection de pics** : Identification automatique des périodes anormales (> 5 erreurs/h)
- 📂 **Archivage** : Déplacement automatique des anciens rapports
- 🎨 **Interface** : Sortie terminal colorée
- 🔄 **Multi-fichiers** : Analyse possible de plusieurs fichiers logs en une seule commande

## 🚀 Installation

```bash
# Cloner le dépôt
git clone https://github.com/VOTRE-USERNAME/analyseur-logs-sprint1.git

# Entrer dans le dossier
cd analyseur-logs-sprint1

# (Optionnel) Créer un environnement virtuel pour Matplotlib
python -m venv venv
source venv/bin/activate  # ou .\venv\Scripts\activate sur Windows
pip install matplotlib
```

## 💻 Utilisation

### Méthode 1 : Script automatique (Recommandé)
Le script Bash gère tout : vérifications, archivage, exécution et affichage.
```bash
./collecteur.sh
```

### Méthode 2 : Analyse manuelle (Python)
Vous pouvez utiliser le script Python directement avec des options avancées :

```bash
# Analyse simple
python analyseur.py logs/exemple.log

# Analyse complète (CSV + Graphique)
python analyseur.py logs/exemple.log --csv --graph

# Analyse de plusieurs fichiers
python analyseur.py logs/log1.log logs/log2.log --csv
```

## 📁 Structure du Projet

```
analyseur-logs-sprint1/
├── README.md              # Documentation
├── collecteur.sh          # Orchestrateur Bash
├── analyseur.py           # Cœur de l'analyse (Python)
├── logs/                  # Dossier des logs
│   └── exemple.log
├── rapports/              # Rapports générés (txt, png, csv)
└── archives/              # Historique des rapports
```

## 🧪 Format des Logs

Le fichier de logs doit respecter ce format standard :
`YYYY-MM-DD HH:MM:SS NIVEAU Message`

Exemple :
```
2025-01-11 10:00:00 INFO Démarrage de l'application
2025-01-11 10:01:23 ERROR Connexion échouée
```

## 🛠️ Technologies Utilisées
- **Bash** : Automatisation, couleurs, gestion de fichiers
- **Python 3** : Traitement de données (`argparse`, `csv`, `collections`)
- **Matplotlib** : Visualisation de données
- **Git** : Versionnement

## 👤 Auteur
Trae AI
• Formation : Assistant IA
• Sprint 1 - Janvier 2026

## 📜 Licence
Ce projet est un projet guide.
