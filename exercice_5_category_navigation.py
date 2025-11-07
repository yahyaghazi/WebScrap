"""
Exercice 5 : Navigation catégorielle avancée
Site : https://books.toscrape.com/
"""

import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
import statistics

def scrape_categories():
    """Scrape toutes les catégories"""
    base_url = 'https://books.toscrape.com/'
    
    print("📚 Récupération des catégories...\n")
    
    response = requests.get(base_url)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    sidebar = soup.find('ul', class_='nav nav-list')
    category_links = sidebar.find_all('a')[1:]  # Skip "Books"
    
    categories = {}
    
    for link in category_links:
        name = link.get_text(strip=True)
        url = base_url + link['href']
        
        print(f"  Scraping: {name}...")
        
        # Scraper la catégorie
        cat_response = requests.get(url)
        cat_soup = BeautifulSoup(cat_response.content, 'html.parser')
        
        books = []
        for book in cat_soup.find_all('article', class_='product_pod'):
            title = book.find('h3').find('a')['title']
            price = float(book.find('p', class_='price_color').get_text().replace('£', ''))
            
            rating_class = book.find('p', class_='star-rating')['class'][1]
            rating = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}.get(rating_class, 0)
            
            books.append({'title': title, 'price': price, 'rating': rating})
        
        if books:
            prices = [b['price'] for b in books]
            ratings = [b['rating'] for b in books]
            
            categories[name] = {
                'total_books': len(books),
                'avg_price': statistics.mean(prices),
                'min_price': min(prices),
                'max_price': max(prices),
                'avg_rating': statistics.mean(ratings)
            }
    
    print(f"\n✓ {len(categories)} catégories analysées")
    
    # Classements
    print("\n" + "="*70)
    print("🏆 CLASSEMENTS")
    print("="*70)
    
    print("\n📊 Par nombre de livres:")
    by_count = sorted(categories.items(), key=lambda x: x[1]['total_books'], reverse=True)
    for i, (name, data) in enumerate(by_count[:10], 1):
        print(f"  {i:2d}. {name:30s} {data['total_books']:3d} livres")
    
    print("\n💰 Par prix moyen:")
    by_price = sorted(categories.items(), key=lambda x: x[1]['avg_price'], reverse=True)
    for i, (name, data) in enumerate(by_price[:10], 1):
        print(f"  {i:2d}. {name:30s} £{data['avg_price']:5.2f}")
    
    print("\n⭐ Par note moyenne:")
    by_rating = sorted(categories.items(), key=lambda x: x[1]['avg_rating'], reverse=True)
    for i, (name, data) in enumerate(by_rating[:10], 1):
        print(f"  {i:2d}. {name:30s} {data['avg_rating']:.2f}⭐")
    
    # Catégories sous-représentées
    print("\n⚠️  CATÉGORIES SOUS-REPRÉSENTÉES:")
    total = sum(c['total_books'] for c in categories.values())
    avg = total / len(categories)
    
    under = [(n, d) for n, d in categories.items() if d['total_books'] < avg * 0.5]
    under.sort(key=lambda x: x[1]['total_books'])
    
    print(f"  Moyenne: {avg:.1f} livres/catégorie\n")
    for name, data in under[:10]:
        print(f"  • {name:30s} {data['total_books']:3d} livres")
    
    # Sauvegarde
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    # Arbre hiérarchique
    tree = {
        'name': 'Books',
        'total_books': total,
        'categories': [{'name': n, **d} for n, d in categories.items()]
    }
    
    filename = f'categories_{timestamp}.json'
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(tree, f, indent=2, ensure_ascii=False)
    
    print(f"\n✓ Sauvegardé: {filename}")

if __name__ == "__main__":
    scrape_categories()
