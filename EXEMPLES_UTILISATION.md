# 💡 Exemples d'utilisation des exercices

## Exercice 1 : Extraction complète des livres

```python
# Exécution basique
python exercice_1_books_complete.py

# Le script va :
# 1. Parcourir toutes les pages (pagination auto)
# 2. Extraire pour chaque livre : titre, prix, note, catégorie, description, stock, image
# 3. Gérer les erreurs 404
# 4. Sauvegarder dans books_complete_YYYYMMDD_HHMMSS.json
```

**Sortie attendue :**
```
🚀 Début du scraping...

Page 1...
  - Extraction: A Light in the Attic...
  - Extraction: Tipping the Velvet...
...

✓ 1000 livres extraits
✓ Sauvegardé: books_complete_20251107_105230.json
```

---

## Exercice 2 : Graphe de citations

```python
# Exécution basique
python exercice_2_quotes_graph.py

# Le script va :
# 1. Extraire toutes les citations
# 2. Visiter chaque page auteur (avec cache)
# 3. Créer les relations entre citations, auteurs et tags
# 4. Exporter en JSON et GraphML
```

**Sortie attendue :**
```
🚀 Scraping quotes...

Page 1...
  ✓ Auteur: Albert Einstein
Page 2...
  (cache) Auteur déjà visité
...

✓ 100 citations
✓ 50 auteurs

📊 TOP 10 AUTEURS:
  1. Albert Einstein: 5 citations
  2. J.K. Rowling: 4 citations
...

✓ Sauvegardé: quotes_graph_20251107_105230.json
✓ GraphML: quotes_graph_20251107_105230.graphml
```

---

## Exercice 3 : Filtrage d'offres d'emploi

```python
# Exécution avec filtre par défaut (Python)
python exercice_3_fake_jobs.py

# Le script va :
# 1. Scraper toutes les offres
# 2. Filtrer celles contenant "Python"
# 3. Détecter les doublons
# 4. Générer des statistiques
# 5. Sauvegarder en CSV
```

**Sortie attendue :**
```
🔍 Scraping jobs (filtre: 'Python')...

  ✓ Senior Python Developer @ Google
  ✓ Python Software Engineer @ Microsoft
  ⚠️  Doublon: Python Developer @ Amazon

✓ 25 offres extraites

📊 STATISTIQUES:

🏙️  Par ville:
  San Francisco: 8
  New York: 5
  Remote: 12

📋 Par type:
  Senior: 12
  Junior: 3
  Standard: 10

✓ Sauvegardé: jobs_python_20251107_105230.csv
```

---

## Exercice 4 : Analyse de marché

```python
# Exécution basique
python exercice_4_market_analysis.py

# Le script va :
# 1. Scraper les livres
# 2. Calculer statistiques par note
# 3. Analyser distribution des prix
# 4. Calculer corrélation prix/note
```

**Sortie attendue :**
```
📚 Scraping pour analyse...

✓ 1000 livres analysés

==================================================================
📊 ANALYSES
==================================================================

💰 PRIX MOYEN PAR NOTE:
  5⭐: £45.23 (200 livres)
  4⭐: £38.67 (350 livres)
  3⭐: £32.45 (300 livres)
  2⭐: £28.90 (100 livres)
  1⭐: £25.12 (50 livres)

⭐ DISTRIBUTION DES NOTES:
  5⭐: ████████████████ 200 (20.0%)
  4⭐: ████████████████████████ 350 (35.0%)
  3⭐: ████████████████████ 300 (30.0%)
  2⭐: ████ 100 (10.0%)
  1⭐: ██ 50 (5.0%)

📦 ANALYSE DES STOCKS:
  En stock: 950
  Rupture: 50
  Disponibilité: 95.0%

📈 TENDANCES PRIX:
  Prix moyen: £35.50
  Prix médian: £33.20
  Prix min/max: £10.00 / £59.99
  Écart-type: £12.34

🔍 CORRÉLATION PRIX/NOTE:
  Coefficient: 0.456
  → Corrélation modérée

✓ Rapport: market_analysis_20251107_105230.json
```

---

## Exercice 6 : Scraper résilient

```python
# Exécution avec gestion d'erreurs avancée
python exercice_6_resilient_scraper.py

# Le script va :
# 1. Scraper avec retry intelligent
# 2. Gérer les timeouts adaptatifs
# 3. Sauvegarder des checkpoints
# 4. Logger toutes les opérations
# 5. Générer un rapport de performance
```

**Sortie attendue :**
```
==================================================================
🛡️  SCRAPER RÉSILIENT
==================================================================

Caractéristiques:
  • Retry intelligent
  • Timeouts adaptatifs
  • Logging détaillé
  • Sauvegarde auto
  • Reprise sur interruption
  • Détection de blocage IP

🚀 Démarrage

Page 1...
  📊 10/10 (100.0% succès) | Retries: 0
  ✓ Checkpoint: 20 livres

Page 5...
  📊 48/50 (96.0% succès) | Retries: 2

[Si interruption avec Ctrl+C]
⚠️  Interruption
✓ Progression sauvegardée

==================================================================
📊 RAPPORT FINAL
==================================================================

📚 Livres: 1000
🌐 Requêtes: 1050
✓ Succès: 1040
❌ Échecs: 10
🔄 Retries: 15

✓ Final: books_resilient_20251107_105230.json
```

---

## Exercice 8 : Multi-sources en parallèle

```python
# Exécution avec comparaison séquentiel vs parallèle
python exercice_8_multi_sources.py

# Le script va :
# 1. Scraper Books, Quotes et Jobs séquentiellement
# 2. Scraper les mêmes sources en parallèle
# 3. Comparer les performances
# 4. Agréger toutes les données
```

**Sortie attendue :**
```
==================================================================
🌐 SCRAPING MULTI-SOURCES
==================================================================

🔄 MODE SÉQUENTIEL
==================================================================
  📚 Scraping Books...
  💬 Scraping Quotes...
  💼 Scraping Jobs...

✓ Temps total: 15.34s

⚡ MODE PARALLÈLE
==================================================================
  📚 Scraping Books...
  💬 Scraping Quotes...
  💼 Scraping Jobs...

✓ Temps total: 6.12s

📊 COMPARAISON DES PERFORMANCES
==================================================================

⏱️  Temps séquentiel: 15.34s
⏱️  Temps parallèle: 6.12s
🚀 Accélération: 2.51x
📈 Gain: 60.1%

📋 Détails par source:

  BOOKS:
    Séquentiel: 5.23s - 10 items
    Parallèle:  5.21s - 10 items

  QUOTES:
    Séquentiel: 4.89s - 10 items
    Parallèle:  4.87s - 10 items

  JOBS:
    Séquentiel: 5.22s - 10 items
    Parallèle:  5.19s - 10 items

📦 AGRÉGATION DES DONNÉES
==================================================================
  • books: 10 items
  • quotes: 10 items
  • jobs: 10 items

✓ Total: 30 items agrégés

✓ Export: multi_source_20251107_105230.json
```

---

## Exercice 9 : Authentification

```python
# Exécution avec authentification complète
python exercice_9_authentication.py

# Le script va :
# 1. Se connecter au site
# 2. Maintenir la session
# 3. Scraper le contenu protégé
# 4. Rafraîchir la session
# 5. Se déconnecter proprement
```

**Sortie attendue :**
```
==================================================================
🔐 AUTHENTIFICATION ET GESTION DE SESSIONS
==================================================================

Fonctionnalités:
  • Authentification complète
  • Gestion de session
  • Récupération token CSRF
  • Rafraîchissement auto
  • Gestion des cookies
  • Logout propre

==================================================================
🎭 DÉMONSTRATION COMPLÈTE
==================================================================

🔐 AUTHENTIFICATION
==================================================================
✓ Connecté en tant que 'admin'
✓ Session ID: ['session']

✓ Session active

📚 SCRAPING CONTENU PROTÉGÉ
==================================================================
✓ 10 citations extraites

🔄 RAFRAÎCHISSEMENT SESSION
==================================================================
  Session toujours valide

✓ Session sauvegardée: session_data_20251107_105230.json

🚪 DÉCONNEXION
==================================================================
✓ Déconnecté
✓ Cookies effacés

⚠️  Session inactive

==================================================================
✓ DÉMONSTRATION TERMINÉE
==================================================================
```

---

## 🎯 Conseils d'utilisation

### Pour tester rapidement
Modifiez les scripts pour limiter le nombre de pages :
```python
# Dans exercice_1_books_complete.py
while page <= 3:  # Limiter à 3 pages
    ...
```

### Pour déboguer
Activez les logs verbeux :
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Pour reprendre après interruption
L'exercice 6 crée automatiquement des checkpoints :
```bash
# Interrompre avec Ctrl+C, puis relancer
python exercice_6_resilient_scraper.py
# Il reprendra où il s'est arrêté
```

### Pour personnaliser les filtres
Dans l'exercice 3 :
```python
scrape_jobs('JavaScript')  # Au lieu de 'Python'
```

---

## 📁 Fichiers générés

Après exécution, vous trouverez :
```
./
├── books_complete_20251107_105230.json
├── quotes_graph_20251107_105230.json
├── quotes_graph_20251107_105230.graphml
├── jobs_python_20251107_105230.csv
├── market_analysis_20251107_105230.json
├── categories_20251107_105230.json
├── books_resilient_20251107_105230.json
├── books_cleaned_20251107_105230.json
├── quality_report_20251107_105230.json
├── multi_source_20251107_105230.json
├── session_data_20251107_105230.json
├── scraper.log
└── checkpoint.json
```

---

Bonne pratique du web scraping ! 🚀
