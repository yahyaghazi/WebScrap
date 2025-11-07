# 9 Exercices de Web Scraping - BeautifulSoup

## 📋 Liste des exercices

### Exercice 1 : Books to Scrape - Extraction complète
**Fichier**: `exercice_1_books_complete.py`
**Site**: https://books.toscrape.com/
**Objectifs**:
- Extraire tous les livres avec pagination automatique
- Récupérer titre, prix, note, catégorie, description, stock, image HD
- Gérer les erreurs 404
- Sauvegarder avec timestamp

**Exécution**:
```bash
python exercice_1_books_complete.py
```

---

### Exercice 2 : Quotes to Scrape - Graphe de données
**Fichier**: `exercice_2_quotes_graph.py`
**Site**: http://quotes.toscrape.com/
**Objectifs**:
- Extraire citations avec métadonnées
- Visiter pages auteurs (biographie, naissance, etc.)
- Créer relations Citation → Auteur → Tags
- System de cache pour éviter requêtes répétées
- Export JSON et GraphML

**Exécution**:
```bash
python exercice_2_quotes_graph.py
```

---

### Exercice 3 : Fake Jobs - Filtres avancés
**Fichier**: `exercice_3_fake_jobs.py`
**Site**: https://realpython.github.io/fake-jobs/
**Objectifs**:
- Filtrer offres contenant "Python"
- Nettoyer et standardiser les dates
- Classer par type de contrat et localisation
- Détecter les doublons
- Statistiques par ville et type

**Exécution**:
```bash
python exercice_3_fake_jobs.py
```

---

### Exercice 4 : Analyse de marché livresque
**Fichier**: `exercice_4_market_analysis.py`
**Site**: https://books.toscrape.com/
**Objectifs**:
- Calculer prix moyen par note et catégorie
- Identifier tendances de prix
- Détecter ruptures de stock
- Analyser distribution des ratings
- Calculer corrélation note/prix

**Exécution**:
```bash
python exercice_4_market_analysis.py
```

---

### Exercice 5 : Navigation catégorielle avancée
**Fichier**: `exercice_5_category_navigation.py`
**Site**: https://books.toscrape.com/
**Objectifs**:
- Cartographier l'arborescence des catégories
- Calculer stats par catégorie (nombre, prix, notes)
- Générer classements
- Détecter catégories sous-représentées
- Export arborescent (JSON nested)

**Exécution**:
```bash
python exercice_5_category_navigation.py
```

---

### Exercice 6 : Scraper résilient
**Fichier**: `exercice_6_resilient_scraper.py`
**Site**: http://books.toscrape.com/
**Objectifs**:
- Système de retry intelligent
- Timeouts adaptatifs
- Logging détaillé
- Sauvegarde automatique de progression
- Reprise sur interruption
- Détection blocage IP
- Rapport de performance

**Exécution**:
```bash
python exercice_6_resilient_scraper.py
```

---

### Exercice 7 : Pipeline de data cleaning
**Fichier**: `exercice_7_data_cleaning.py`
**Site**: https://books.toscrape.com/
**Objectifs**:
- Nettoyer et standardiser tous les champs
- Valider cohérence des données
- Corriger encodages problématiques
- Détection automatique d'anomalies
- Imputation des valeurs manquantes
- Rapport de qualité

**Exécution**:
```bash
python exercice_7_data_cleaning.py
```

---

### Exercice 8 : Scraping multi-sources
**Fichier**: `exercice_8_multi_sources.py`
**Sites**: Books, Quotes, Fake Jobs
**Objectifs**:
- Architecture modulaire pour multiples sources
- Unification du format de sortie
- Gestion de schémas différents
- Parallel processing des sources
- Comparaison des performances
- Agrégation intelligente

**Exécution**:
```bash
python exercice_8_multi_sources.py
```

---

### Exercice 9 : Authentification et sessions
**Fichier**: `exercice_9_authentication.py`
**Site**: http://quotes.toscrape.com/login
**Objectifs**:
- Gérer authentification complète
- Maintenir session active
- Accéder contenu protégé
- Gérer cookies et tokens
- Automatisation login/logout
- Refresh automatique de session

**Exécution**:
```bash
python exercice_9_authentication.py
```

---

## 🚀 Installation des dépendances

```bash
pip install requests beautifulsoup4 lxml
```

## 📝 Notes importantes

### Éthique du scraping
- Toujours respecter robots.txt
- Limiter la fréquence des requêtes
- Vérifier les conditions d'utilisation des sites

### Structure des fichiers de sortie
Tous les exercices génèrent des fichiers avec timestamp:
- `books_complete_YYYYMMDD_HHMMSS.json`
- `quotes_graph_YYYYMMDD_HHMMSS.json`
- `jobs_python_YYYYMMDD_HHMMSS.csv`
- etc.

### Logs et checkpoints
- Exercice 6 génère `scraper.log` et `checkpoint.json`
- Permet la reprise en cas d'interruption

## 🎯 Niveau de difficulté

1. ⭐ Exercice 1 - Basique avec pagination
2. ⭐⭐ Exercice 2 - Graphe de données + cache
3. ⭐ Exercice 3 - Filtres et CSV
4. ⭐⭐ Exercice 4 - Analyses statistiques
5. ⭐⭐ Exercice 5 - Navigation hiérarchique
6. ⭐⭐⭐ Exercice 6 - Résilience avancée
7. ⭐⭐ Exercice 7 - Data cleaning
8. ⭐⭐⭐ Exercice 8 - Multi-threading
9. ⭐⭐⭐ Exercice 9 - Authentification

## 📊 Outputs attendus

Chaque exercice génère:
- Des fichiers de données (JSON/CSV/GraphML)
- Des statistiques et analyses
- Des rapports de performance/qualité

## 💡 Conseils

- Testez d'abord avec peu de pages/items
- Vérifiez les logs pour le debugging
- Utilisez les checkpoints pour reprendre
- Respectez les délais entre requêtes
