# DataViz Dashboard — Visualisation de Données avec Flask & Plotly

> **Une solution interactive et performante pour transformer vos données brutes en insights visuels exploitables.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0.0-black?style=for-the-badge&logo=flask&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.18.0-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Status](https://img.shields.io/badge/Status-Fonctionnel-success?style=for-the-badge)

---

## 📌 Présentation Générale

### 🎯 Objectif du Projet
Le projet **DataViz Dashboard** est une application web conçue pour simplifier l'analyse de données d'entreprise (ventes, revenus, trafic utilisateurs). Il offre une interface centralisée permettant de visualiser instantanément des indicateurs clés de performance (KPIs) et des graphiques interactifs.

### 🧩 Problématique
Dans un contexte où les données sont omniprésentes mais souvent dispersées dans des fichiers statiques (Excel, CSV, JSON), l'extraction d'informations pertinentes devient complexe et chronophage. Ce projet répond au besoin de **centralisation** et de **visualisation dynamique** pour faciliter la prise de décision.

### 💎 Valeur Ajoutée
*   **Interactivité Totale** : Exploration des données via des graphiques Plotly (zoom, survol, sélection).
*   **Flexibilité** : Prise en charge de multiples formats de fichiers (CSV, Excel, JSON).
*   **Autonomie** : Génération automatique de données de démonstration pour tester l'interface sans configuration préalable.

---

## 🚀 Fonctionnalités Principales

Le tableau de bord s'articule autour de plusieurs modules clés :

### 📊 Visualisation & Analyse
*   **Graphiques Dynamiques** : Courbes d'évolution, Diagrammes en barres, Diagrammes circulaires (Pie charts), Nuages de points (Scatter plots).
*   **KPIs en Temps Réel** : Affichage instantané du Total des Ventes, Revenu Moyen, Pic d'Utilisateurs, et Volume de Données.

### 📂 Gestion des Données
*   **Import Multi-Format** : Support natif des fichiers `.csv`, `.xlsx` et `.json`.
*   **Détection Intelligente** : Identification automatique des colonnes numériques et temporelles lors de l'import.
*   **Mode Démonstration** : Générateur de données aléatoires intégré pour une prise en main immédiate.

### ⚡ Interface Utilisateur
*   **Design Responsive** : Adaptabilité aux différents écrans (Desktop/Tablette).
*   **Sidebar de Navigation** : Accès rapide aux différentes sections (Overview, Analytics, Reports).
*   **Refresh API** : Mise à jour des données sans rechargement de page.

---

## 🏗️ Architecture du Projet

L'application suit une architecture **MVC (Modèle-Vue-Contrôleur)** simplifiée, propre au framework Flask.

```
📁 DataViz_Dashboard/
│
├── 📄 app.py                # Contrôleur principal (Routes & Logique métier)
├── 📄 requirements.txt      # Liste des dépendances Python
├── 📂 static/               # Actifs statiques (CSS, JS, Images)
├── 📂 templates/            # Vues HTML (Jinja2)
│   └── 📄 index.html        # Template principal du tableau de bord
└── 📂 uploads/              # Dossier temporaire pour les fichiers importés
```

---

## 🛠️ Technologies & Outils

### Backend
*   **Python 3.x** : Langage principal.
*   **Flask** : Framework web léger pour le routage et le serveur.
*   **Pandas & NumPy** : Manipulation puissante des dataframes et calculs statistiques.
*   **Werkzeug** : Gestion sécurisée des fichiers uploadés.

### Frontend
*   **HTML5 / CSS3** : Structure et mise en forme (Design Grid/Flexbox personnalisé).
*   **JavaScript (ES6+)** : Logique côté client et manipulation du DOM.
*   **Plotly.js** : Moteur de rendu des graphiques interactifs via l'intégration Plotly Python.

### Format de Données
*   **JSON** : Échange de données entre le backend (Flask) et le frontend (Plotly).

---

## 🚦 État d'Avancement

| Module | Statut | Commentaire |
| :--- | :---: | :--- |
| **Génération de Données (Mock)** | ✅ Terminé | Simulation réaliste incluse. |
| **Visualisation (Charts)** | ✅ Terminé | 4 types de graphiques implémentés. |
| **Calcul des KPIs** | ✅ Terminé | Agrégation dynamique des métriques. |
| **Import de Fichiers (Upload)** | ✅ Terminé | Support CSV, Excel, JSON opérationnel. |
| **Interface Frontend** | ✅ Terminé | Responsive et stylisé. |
| **Authentification** | 🚧 À faire | Prévu pour la v2.0. |

> **Indicateur de Maturité** : Le projet est en phase de **Release Candidate (RC)**, fonctionnel et prêt pour la démonstration.

---

## 💻 Installation & Exécution

### Prérequis
*   Python 3.8 ou supérieur installé.
*   pip (gestionnaire de paquets Python).

### Étapes d'installation

1.  **Cloner le dépôt**
    ```bash
    git clone https://github.com/ELODM/DataViz-Dashboard.git
    cd DataViz-Dashboard
    ```

2.  **Créer un environnement virtuel (recommandé)**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Installer les dépendances**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Lancer l'application**
    ```bash
    python app.py
    ```

5.  **Accéder au tableau de bord**
    Ouvrez votre navigateur et allez sur : `http://localhost:5000`

---

## 📖 Utilisation

### Scénario 1 : Découverte (Mode Démo)
Dès l'ouverture, l'application charge un jeu de données aléatoire. Vous pouvez interagir avec les graphiques, survoler les points pour voir les détails, et cliquer sur le bouton **"Refresh"** pour générer un nouveau scénario.

### Scénario 2 : Analyse de vos propres données
1.  Cliquez sur le bouton **"Upload Data"**.
2.  Sélectionnez votre fichier (ex: `ventes_Q1.csv` ou `donnees_2024.xlsx`).
3.  Le tableau de bord se met à jour automatiquement avec vos métriques et vos courbes.

---

## 🛡️ Bonnes Pratiques & Choix Techniques

*   **Plotly vs Matplotlib** : Le choix de **Plotly** s'est imposé pour sa capacité à générer des graphiques interactifs web-native (zoom, tooltips), contrairement aux images statiques de Matplotlib, offrant ainsi une meilleure expérience utilisateur.
*   **Traitement Pandas** : L'utilisation de **Pandas** assure la robustesse du traitement des données, permettant la gestion facile des valeurs manquantes (`fillna`) et la conversion des types de données (dates) avant visualisation.
*   **Sécurité** : Utilisation de `secure_filename` pour prévenir les failles lors de l'upload de fichiers.

---

## 🔮 Améliorations Futures (Roadmap)

*   [ ] **Authentification Utilisateur** : Système de login pour sauvegarder ses propres dashboards.
*   [ ] **Export PDF** : Fonctionnalité pour générer un rapport téléchargeable.
*   [ ] **Database** : Connexion à une base de données SQL (SQLite/PostgreSQL) pour la persistance des données.
*   [ ] **Mode Sombre** : Switch clair/sombre pour l'interface.

---

## 👤 Auteur & Contact

**Salma El-Odmi**  
*Ingénieure & Développeuse Passionnée par la Data et le Web.*

*   **GitHub** : [github.com/ELODM](https://github.com/ELODM)
*   **Projet** : DataViz Dashboard

---
*Ce projet a été réalisé dans un cadre académique pour démontrer la maîtrise des technologies Flask et de la visualisation de données.*
