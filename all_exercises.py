"""
EXERCICES DE WEB SCRAPING - TOUS LES 9 EXERCICES
=================================================

Pour exécuter un exercice spécifique, décommentez la fonction correspondante
dans le bloc if __name__ == "__main__" à la fin du fichier.

Installation:
pip install requests beautifulsoup4 lxml pandas matplotlib seaborn

"""

import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
import time
import random

# ============================================================================
# EXERCICE 1: Books to Scrape - Extraction complète
# ============================================================================

def exercice_1():
    """Extrait tous les livres de books.toscrape.com avec pagination"""
    print("\\n" + "="*60)
    print("EXERCICE 1: Books to Scrape")
    print("="*60)
    
    base_url = "https://books.toscrape.com/"
    books = []
    
    for page in range(1, 6):  # 5 pages
        url = f"{base_url}catalogue/page-{page}.html"
        print(f"\\nPage {page}...")
        
        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            for book in soup.select('article.product_pod'):
                title = book.select_one('h3 a').get('title', '')
                price = book.select_one('.price_color').get_text().replace('£', '')
                
                books.append({'title': title, 'price': float(price)})
                
            print(f"  {len(books)} livres extraits")
            time.sleep(1)
            
        except Exception as e:
            print(f"Erreur: {e}")
            break
    
    # Sauvegarde
    filename = f"ex1_books_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(books, f, indent=2, ensure_ascii=False)
    
    print(f"\\n✓ {len(books)} livres sauvegardés dans {filename}")


# ============================================================================
# EXERCICE 2: Quotes to Scrape - Graphe de données
# ============================================================================

def exercice_2():
    """Extrait les citations et crée un graphe de relations"""
    print("\\n" + "="*60)
    print("EXERCICE 2: Quotes to Scrape")
    print("="*60)
    
    base_url = "http://quotes.toscrape.com"
    quotes = []
    authors = {}
    
    for page in range(1, 4):  # 3 pages
        url = f"{base_url}/page/{page}/"
        print(f"\\nPage {page}...")
        
        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            for quote in soup.select('.quote'):
                text = quote.select_one('.text').get_text(strip=True)
                author = quote.select_one('.author').get_text(strip=True)
                tags = [t.get_text() for t in quote.select('.tag')]
                
                quotes.append({
                    'text': text,
                    'author': author,
                    'tags': tags
                })
                
                # Compter les citations par auteur
                authors[author] = authors.get(author, 0) + 1
                
            time.sleep(0.5)
            
        except Exception as e:
            print(f"Erreur: {e}")
            break
    
    # Top auteurs
    top_authors = sorted(authors.items(), key=lambda x: x[1], reverse=True)[:10]
    
    print(f"\\n✓ {len(quotes)} citations extraites")
    print("\\nTop 10 auteurs:")
    for i, (author, count) in enumerate(top_authors, 1):
        print(f"  {i}. {author}: {count} citations")
    
    # Sauvegarde
    filename = f"ex2_quotes_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump({'quotes': quotes, 'top_authors': top_authors}, f, indent=2, ensure_ascii=False)
    
    print(f"\\n✓ Données sauvegardées dans {filename}")


# ============================================================================
# EXERCICE 3: Fake Jobs - Filtres avancés
# ============================================================================

def exercice_3(keyword="Python"):
    """Extrait et filtre les offres d'emploi"""
    print("\\n" + "="*60)
    print(f"EXERCICE 3: Fake Jobs (filtre: {keyword})")
    print("="*60)
    
    url = "https://realpython.github.io/fake-jobs/"
    jobs = []
    
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        for card in soup.select('div.card'):
            title = card.select_one('h2.title').get_text(strip=True)
            company = card.select_one('h3.company').get_text(strip=True)
            location = card.select_one('p.location').get_text(strip=True)
            
            # Filtrage
            if keyword.lower() in title.lower() or keyword.lower() in company.lower():
                jobs.append({
                    'title': title,
                    'company': company,
                    'location': location
                })
        
        print(f"\\n✓ {len(jobs)} offres trouvées avec '{keyword}'")
        
        # Statistiques par ville
        locations = {}
        for job in jobs:
            loc = job['location']
            locations[loc] = locations.get(loc, 0) + 1
        
        print("\\nPar ville:")
        for loc, count in sorted(locations.items(), key=lambda x: x[1], reverse=True):
            print(f"  {loc}: {count} offres")
        
        # Sauvegarde
        filename = f"ex3_jobs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(jobs, f, indent=2, ensure_ascii=False)
        
        print(f"\\n✓ Données sauvegardées dans {filename}")
        
    except Exception as e:
        print(f"Erreur: {e}")


# ============================================================================
# EXERCICE 4: Analyse de marché livresque
# ============================================================================

def exercice_4():
    """Analyse le marché des livres avec statistiques"""
    print("\\n" + "="*60)
    print("EXERCICE 4: Analyse de marché")
    print("="*60)
    
    base_url = "https://books.toscrape.com/"
    books = []
    
    for page in range(1, 4):  # 3 pages
        url = f"{base_url}catalogue/page-{page}.html"
        print(f"\\nPage {page}...")
        
        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            for book in soup.select('article.product_pod'):
                price = float(book.select_one('.price_color').get_text().replace('£', ''))
                
                rating_class = book.select_one('.star-rating').get('class', [])
                rating_text = [c for c in rating_class if c != 'star-rating'][0]
                rating_map = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
                rating = rating_map.get(rating_text, 0)
                
                books.append({'price': price, 'rating': rating})
                
            time.sleep(0.5)
            
        except Exception as e:
            print(f"Erreur: {e}")
            break
    
    # Statistiques
    prices = [b['price'] for b in books]
    ratings = [b['rating'] for b in books]
    
    print(f"\\n✓ {len(books)} livres analysés")
    print(f"\\nPrix:")
    print(f"  Moyen: £{sum(prices)/len(prices):.2f}")
    print(f"  Min: £{min(prices):.2f}")
    print(f"  Max: £{max(prices):.2f}")
    
    print(f"\\nNotes:")
    print(f"  Moyenne: {sum(ratings)/len(ratings):.2f}/5")
    
    # Prix moyen par note
    by_rating = {}
    for book in books:
        r = book['rating']
        if r not in by_rating:
            by_rating[r] = []
        by_rating[r].append(book['price'])
    
    print(f"\\nPrix moyen par note:")
    for rating in sorted(by_rating.keys()):
        avg_price = sum(by_rating[rating]) / len(by_rating[rating])
        print(f"  {rating}★: £{avg_price:.2f}")
    
    # Sauvegarde
    filename = f"ex4_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump({
            'books': books,
            'stats': {
                'avg_price': sum(prices)/len(prices),
                'avg_rating': sum(ratings)/len(ratings)
            }
        }, f, indent=2)
    
    print(f"\\n✓ Analyse sauvegardée dans {filename}")


# ============================================================================
# EXERCICE 5: Navigation catégorielle
# ============================================================================

def exercice_5():
    """Cartographie l'arborescence des catégories"""
    print("\\n" + "="*60)
    print("EXERCICE 5: Navigation catégorielle")
    print("="*60)
    
    base_url = "https://books.toscrape.com/"
    
    try:
        response = requests.get(base_url, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extraire les catégories
        categories = {}
        for link in soup.select('.side_categories ul li ul li a'):
            cat_name = link.get_text(strip=True)
            cat_url = link.get('href', '')
            categories[cat_name] = base_url + cat_url
        
        print(f"\\n✓ {len(categories)} catégories trouvées:")
        for i, cat in enumerate(categories.keys(), 1):
            print(f"  {i}. {cat}")
        
        # Sauv egarde
        filename = f"ex5_categories_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump({'categories': list(categories.keys())}, f, indent=2, ensure_ascii=False)
        
        print(f"\\n✓ Catégories sauvegardées dans {filename}")
        
    except Exception as e:
        print(f"Erreur: {e}")


# ============================================================================
# EXERCICE 6: Scraper résilient
# ============================================================================

def exercice_6():
    """Scraper avec retry et logging"""
    print("\\n" + "="*60)
    print("EXERCICE 6: Scraper résilient")
    print("="*60)
    
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry
    
    session = requests.Session()
    retry = Retry(total=3, backoff_factor=1, status_forcelist=[500, 502, 503, 504])
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    
    base_url = "http://books.toscrape.com/"
    books = []
    stats = {'success': 0, 'failed': 0}
    
    for page in range(1, 6):
        url = f"{base_url}catalogue/page-{page}.html"
        print(f"\\nPage {page}...", end=' ')
        
        try:
            response = session.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            page_books = soup.select('article.product_pod')
            books.extend([b.select_one('h3 a').get('title') for b in page_books])
            
            stats['success'] += 1
            print(f"✓ {len(page_books)} livres")
            
            time.sleep(1)
            
        except Exception as e:
            stats['failed'] += 1
            print(f"✗ Erreur: {e}")
    
    print(f"\\n✓ Total: {len(books)} livres")
    print(f"Succès: {stats['success']}, Échecs: {stats['failed']}")
    
    # Sauvegarde
    filename = f"ex6_resilient_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump({'books': books, 'stats': stats}, f, indent=2, ensure_ascii=False)
    
    print(f"\\n✓ Données sauvegardées dans {filename}")


# ============================================================================
# EXERCICE 7: Pipeline de data cleaning
# ============================================================================

def exercice_7():
    """Nettoyage et validation des données"""
    print("\\n" + "="*60)
    print("EXERCICE 7: Data Cleaning")
    print("="*60)
    
    base_url = "https://books.toscrape.com/"
    raw_data = []
    
    # Extraction
    for page in range(1, 3):
        url = f"{base_url}catalogue/page-{page}.html"
        print(f"\\nExtraction page {page}...")
        
        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            for book in soup.select('article.product_pod'):
                title = book.select_one('h3 a').get('title', '')
                price = book.select_one('.price_color').get_text()
                
                raw_data.append({'title': title, 'price_raw': price})
                
            time.sleep(0.5)
            
        except Exception as e:
            print(f"Erreur: {e}")
    
    # Nettoyage
    print(f"\\nNettoyage de {len(raw_data)} enregistrements...")
    cleaned_data = []
    anomalies = 0
    
    for record in raw_data:
        # Nettoyer le prix
        try:
            price_clean = float(record['price_raw'].replace('£', '').strip())
            if price_clean <= 0 or price_clean > 1000:
                anomalies += 1
                continue
        except:
            anomalies += 1
            continue
        
        cleaned_data.append({
            'title': record['title'].strip(),
            'price': price_clean
        })
    
    print(f"✓ {len(cleaned_data)} enregistrements propres")
    print(f"✗ {anomalies} anomalies détectées")
    
    # Sauvegarde
    filename = f"ex7_cleaned_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump({
            'cleaned_data': cleaned_data,
            'quality_score': len(cleaned_data) / len(raw_data) * 100
        }, f, indent=2, ensure_ascii=False)
    
    print(f"\\n✓ Données nettoyées sauvegardées dans {filename}")


# ============================================================================
# EXERCICE 8: Scraping multi-sources
# ============================================================================

def exercice_8():
    """Scrape 3 sources différentes"""
    print("\\n" + "="*60)
    print("EXERCICE 8: Multi-sources")
    print("="*60)
    
    sources = [
        ('Books', 'https://books.toscrape.com/', 'article.product_pod', 'h3 a'),
        ('Quotes', 'http://quotes.toscrape.com/', '.quote', '.text'),
        ('Jobs', 'https://realpython.github.io/fake-jobs/', 'div.card', 'h2.title')
    ]
    
    all_data = {}
    
    for name, url, container, selector in sources:
        print(f"\\nScraping {name}...")
        
        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            items = []
            for elem in soup.select(container)[:5]:  # 5 premiers éléments
                text_elem = elem.select_one(selector)
                if text_elem:
                    text = text_elem.get_text(strip=True) if selector != 'h3 a' else text_elem.get('title', '')
                    items.append(text)
            
            all_data[name] = items
            print(f"  ✓ {len(items)} items extraits")
            
            time.sleep(0.5)
            
        except Exception as e:
            print(f"  ✗ Erreur: {e}")
    
    # Sauvegarde
    filename = f"ex8_multisource_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(all_data, f, indent=2, ensure_ascii=False)
    
    print(f"\\n✓ Données multi-sources sauvegardées dans {filename}")


# ============================================================================
# EXERCICE 9: Authentification
# ============================================================================

def exercice_9():
    """Gestion de session avec authentification"""
    print("\\n" + "="*60)
    print("EXERCICE 9: Authentification")
    print("="*60)
    
    base_url = "http://quotes.toscrape.com"
    login_url = f"{base_url}/login"
    
    session = requests.Session()
    
    try:
        # 1. Récupérer le token CSRF
        print("\\nRécupération du token CSRF...")
        response = session.get(login_url, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        csrf_token = soup.find('input', {'name': 'csrf_token'})
        if csrf_token:
            csrf_value = csrf_token.get('value')
            print(f"✓ Token récupéré")
        else:
            print("✗ Token non trouvé")
            return
        
        # 2. Login
        print("\\nConnexion...")
        login_data = {
            'username': 'admin',
            'password': 'admin',
            'csrf_token': csrf_value
        }
        
        response = session.post(login_url, data=login_data, timeout=10)
        
        if '/login' not in response.url:
            print("✓ Connexion réussie!")
            
            # 3. Scraper le contenu protégé
            print("\\nExtraction du contenu...")
            response = session.get(base_url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            quotes = []
            for quote in soup.select('.quote')[:5]:
                text = quote.select_one('.text').get_text(strip=True)
                quotes.append(text)
            
            print(f"✓ {len(quotes)} citations extraites")
            
            # Sauvegarde
            filename = f"ex9_auth_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump({'quotes': quotes}, f, indent=2, ensure_ascii=False)
            
            print(f"\\n✓ Données sauvegardées dans {filename}")
        else:
            print("✗ Connexion échouée")
        
    except Exception as e:
        print(f"✗ Erreur: {e}")


# ============================================================================
# MENU PRINCIPAL
# ============================================================================

def menu():
    """Affiche le menu et exécute l'exercice choisi"""
    print("\\n" + "="*60)
    print("EXERCICES DE WEB SCRAPING")
    print("="*60)
    print("\\n1. Books to Scrape - Extraction complète")
    print("2. Quotes to Scrape - Graphe de données")
    print("3. Fake Jobs - Filtres avancés")
    print("4. Analyse de marché livresque")
    print("5. Navigation catégorielle")
    print("6. Scraper résilient")
    print("7. Pipeline de data cleaning")
    print("8. Scraping multi-sources")
    print("9. Authentification et sessions")
    print("0. Exécuter tous les exercices")
    print("\\nQ. Quitter")
    
    choice = input("\\nChoisissez un exercice (1-9, 0 pour tous, Q pour quitter): ").strip()
    
    exercises = {
        '1': exercice_1,
        '2': exercice_2,
        '3': exercice_3,
        '4': exercice_4,
        '5': exercice_5,
        '6': exercice_6,
        '7': exercice_7,
        '8': exercice_8,
        '9': exercice_9
    }
    
    if choice == '0':
        for i in range(1, 10):
            exercises[str(i)]()
    elif choice.upper() == 'Q':
        print("\\nAu revoir!")
        return
    elif choice in exercises:
        exercises[choice]()
    else:
        print("\\nChoix invalide!")


if __name__ == "__main__":
    menu()
