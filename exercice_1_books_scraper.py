"""
Exercice 1: Books to Scrape - Extraction complète
Site: https://books.toscrape.com/
"""

import requests
from bs4 import BeautifulSoup
import json
import time
import random
from datetime import datetime
from typing import Dict, List, Optional


class BooksToScrape:
    def __init__(self, base_url: str = "https://books.toscrape.com/"):
        self.base_url = base_url
        self.session = requests.Session()
        self.books_data = []
        
    def respectful_delay(self, min_delay: float = 1.0, max_delay: float = 2.0):
        """Pause aléatoire entre les requêtes"""
        time.sleep(random.uniform(min_delay, max_delay))
    
    def convert_rating_to_number(self, rating_text: str) -> int:
        """Convertit le texte de rating en nombre"""
        rating_map = {
            'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5
        }
        return rating_map.get(rating_text, 0)
    
    def extract_price(self, price_text: str) -> float:
        """Extrait et convertit le prix en float"""
        try:
            return float(price_text.replace('£', '').strip())
        except ValueError:
            return 0.0
    
    def scrape_all_books(self):
        """Scrape tous les livres avec pagination automatique"""
        current_url = self.base_url + "catalogue/page-1.html"
        page_number = 1
        
        while current_url and page_number <=5:
            print(f"\\nScraping page {page_number}: {current_url}")
            
            try:
                response = self.session.get(current_url, timeout=10)
                soup = BeautifulSoup(response.content, 'html.parser')
                
                books = soup.select('article.product_pod')
                print(f"Trouvé {len(books)} livres")
                
                for book in books:
                    title = book.select_one('h3 a').get('title', '')
                    price = self.extract_price(book.select_one('.price_color').get_text())
                    
                    self.books_data.append({
                        'title': title,
                        'price': price
                    })
                
                # Page suivante
                next_btn = soup.select_one('.next a')
                if next_btn:
                    from urllib.parse import urljoin
                    current_url = urljoin(current_url, next_btn.get('href'))
                    page_number += 1
                    self.respectful_delay()
                else:
                    break
                    
            except Exception as e:
                print(f"Erreur: {e}")
                break
    
    def save_to_json(self):
        """Sauvegarde les données en JSON"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"books_data_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.books_data, f, indent=2, ensure_ascii=False)
        
        print(f"\\nDonnées sauvegardées: {filename}")


if __name__ == "__main__":
    print("=== Exercice 1: Books to Scrape ===\\n")
    scraper = BooksToScrape()
    scraper.scrape_all_books()
    scraper.save_to_json()
