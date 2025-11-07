"""
Exercice 4 : Analyse de marché livresque
Site : https://books.toscrape.com/
"""

import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
import statistics

def scrape_and_analyze():
    """Scrape et analyse le marché"""
    base_url = 'https://books.toscrape.com/'
    books = []
    
    print("📚 Scraping pour analyse...\n")
    
    response = requests.get(base_url)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    for book in soup.find_all('article', class_='product_pod'):
        title = book.find('h3').find('a')['title']
        price = float(book.find('p', class_='price_color').get_text().replace('£', ''))
        
        rating_class = book.find('p', class_='star-rating')['class'][1]
        rating = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}.get(rating_class, 0)
        
        availability = book.find('p', class_='instock availability').get_text(strip=True)
        out_of_stock = 'out of stock' in availability.lower()
        
        books.append({
            'title': title,
            'price': price,
            'rating': rating,
            'out_of_stock': out_of_stock
        })
    
    print(f"✓ {len(books)} livres analysés\n")
    
    # Analyses
    print("="*70)
    print("📊 ANALYSES")
    print("="*70)
    
    # Par note
    print("\n💰 PRIX MOYEN PAR NOTE:")
    rating_prices = {}
    for book in books:
        if book['rating'] not in rating_prices:
            rating_prices[book['rating']] = []
        rating_prices[book['rating']].append(book['price'])
    
    for rating in sorted(rating_prices.keys(), reverse=True):
        avg = statistics.mean(rating_prices[rating])
        print(f"  {rating}⭐: £{avg:.2f} ({len(rating_prices[rating])} livres)")
    
    # Distribution des notes
    print("\n⭐ DISTRIBUTION DES NOTES:")
    rating_counts = {}
    for book in books:
        rating_counts[book['rating']] = rating_counts.get(book['rating'], 0) + 1
    
    total = len(books)
    for rating in sorted(rating_counts.keys(), reverse=True):
        count = rating_counts[rating]
        pct = count / total * 100
        bar = '█' * int(pct / 5)
        print(f"  {rating}⭐: {bar} {count} ({pct:.1f}%)")
    
    # Stocks
    print("\n📦 ANALYSE DES STOCKS:")
    out_of_stock = [b for b in books if b['out_of_stock']]
    in_stock = [b for b in books if not b['out_of_stock']]
    print(f"  En stock: {len(in_stock)}")
    print(f"  Rupture: {len(out_of_stock)}")
    print(f"  Disponibilité: {len(in_stock)/len(books)*100:.1f}%")
    
    # Tendances prix
    print("\n📈 TENDANCES PRIX:")
    prices = [b['price'] for b in books]
    print(f"  Prix moyen: £{statistics.mean(prices):.2f}")
    print(f"  Prix médian: £{statistics.median(prices):.2f}")
    print(f"  Prix min/max: £{min(prices):.2f} / £{max(prices):.2f}")
    print(f"  Écart-type: £{statistics.stdev(prices):.2f}")
    
    # Corrélation prix/note
    print("\n🔍 CORRÉLATION PRIX/NOTE:")
    p = prices
    r = [b['rating'] for b in books]
    n = len(p)
    
    corr_num = n * sum(p[i] * r[i] for i in range(n)) - sum(p) * sum(r)
    corr_den = ((n * sum(x**2 for x in p) - sum(p)**2) * (n * sum(x**2 for x in r) - sum(r)**2))**0.5
    corr = corr_num / corr_den if corr_den != 0 else 0
    
    print(f"  Coefficient: {corr:.3f}")
    if abs(corr) < 0.3:
        print("  → Corrélation faible")
    elif abs(corr) < 0.7:
        print("  → Corrélation modérée")
    else:
        print("  → Corrélation forte")
    
    # Sauvegarde
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'market_analysis_{timestamp}.json'
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump({'books': books, 'stats': {
            'avg_price': statistics.mean(prices),
            'median_price': statistics.median(prices),
            'correlation': corr
        }}, f, indent=2)
    
    print(f"\n✓ Rapport: {filename}")

if __name__ == "__main__":
    scrape_and_analyze()
