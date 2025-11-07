"""
Exercice 1 : Books to Scrape - Extraction complète
Site : https://books.toscrape.com/
"""

import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
import time
import random

def scrape_all_books():
    """Scrape complet avec pagination"""
    base_url = 'https://books.toscrape.com/'
    all_books = []
    page = 1
    
    print("🚀 Début du scraping...\n")
    
    while True:
        url = f'{base_url}catalogue/page-{page}.html'
        print(f"Page {page}...")
        
        try:
            response = requests.get(url)
            if response.status_code == 404:
                break
                
            soup = BeautifulSoup(response.content, 'html.parser')
            books = soup.find_all('article', class_='product_pod')
            
            if not books:
                break
            
            for book in books:
                title_tag = book.find('h3').find('a')
                title = title_tag['title']
                book_url = base_url + 'catalogue/' + title_tag['href'].replace('../', '')
                
                price = float(book.find('p', class_='price_color').get_text().replace('£', ''))
                
                rating_class = book.find('p', class_='star-rating')['class'][1]
                rating = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}.get(rating_class, 0)
                
                # Détails
                details = get_book_details(book_url)
                time.sleep(random.uniform(0.3, 0.7))
                
                all_books.append({
                    'title': title,
                    'url': book_url,
                    'price': price,
                    'rating': rating,
                    **details
                })
            
            page += 1
            time.sleep(random.uniform(0.5, 1))
            
        except Exception as e:
            print(f"Erreur page {page}: {e}")
            break
    
    # Sauvegarde
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'books_complete_{timestamp}.json'
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump({'total': len(all_books), 'books': all_books}, f, indent=2, ensure_ascii=False)
    
    print(f"\n✓ {len(all_books)} livres extraits")
    print(f"✓ Sauvegardé: {filename}")

def get_book_details(url):
    """Récupère les détails d'un livre"""
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Catégorie
        breadcrumb = soup.find('ul', class_='breadcrumb')
        categories = [li.get_text(strip=True) for li in breadcrumb.find_all('li')]
        category = categories[2] if len(categories) > 2 else 'N/A'
        
        # Description
        desc_tag = soup.find('article', class_='product_page')
        description = ''
        if desc_tag:
            paragraphs = desc_tag.find_all('p')
            if len(paragraphs) > 3:
                description = paragraphs[3].get_text(strip=True)
        
        # Stock
        stock_tag = soup.find('p', class_='instock availability')
        stock = 0
        if stock_tag:
            import re
            match = re.search(r'\d+', stock_tag.get_text())
            stock = int(match.group()) if match else 0
        
        # Image
        img_tag = soup.find('img')
        image_url = 'https://books.toscrape.com/' + img_tag['src'].replace('../../', '') if img_tag else ''
        
        return {
            'category': category,
            'description': description[:200],
            'stock': stock,
            'image_url': image_url
        }
    except:
        return {'category': 'N/A', 'description': '', 'stock': 0, 'image_url': ''}

if __name__ == "__main__":
    scrape_all_books()
