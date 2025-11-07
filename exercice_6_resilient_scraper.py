"""
Exercice 6 : Scraper résilient
Site : http://books.toscrape.com/
"""

import requests
from bs4 import BeautifulSoup
import json
import time
import random
from datetime import datetime
import logging

class ResilientScraper:
    def __init__(self, checkpoint_file='checkpoint.json'):
        self.base_url = 'http://books.toscrape.com/'
        self.books = []
        self.checkpoint_file = checkpoint_file
        self.stats = {
            'total_requests': 0,
            'successful': 0,
            'failed': 0,
            'retries': 0,
            'start_time': None
        }
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('scraper.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        self.load_checkpoint()
    
    def save_checkpoint(self):
        """Sauvegarde auto"""
        checkpoint = {
            'books': self.books,
            'stats': self.stats,
            'timestamp': datetime.now().isoformat()
        }
        
        with open(self.checkpoint_file, 'w', encoding='utf-8') as f:
            json.dump(checkpoint, f, indent=2)
        
        self.logger.info(f"✓ Checkpoint: {len(self.books)} livres")
    
    def load_checkpoint(self):
        """Charger checkpoint"""
        try:
            with open(self.checkpoint_file, 'r') as f:
                checkpoint = json.load(f)
                self.books = checkpoint.get('books', [])
                self.stats = checkpoint.get('stats', self.stats)
                self.logger.info(f"✓ Chargé: {len(self.books)} livres")
                return True
        except FileNotFoundError:
            self.logger.info("Nouveau démarrage")
            return False
    
    def adaptive_delay(self, failures=0):
        """Délai adaptatif"""
        delay = 1.0 * (1 + failures * 0.5) + random.uniform(0, 1)
        time.sleep(delay)
    
    def intelligent_retry(self, url, max_retries=3):
        """Retry intelligent"""
        for attempt in range(max_retries):
            try:
                self.stats['total_requests'] += 1
                timeout = 10 + (attempt * 5)
                
                response = requests.get(url, timeout=timeout)
                
                if response.status_code == 429:
                    self.logger.warning("⚠️  Limite débit (429)")
                    time.sleep(60 * (attempt + 1))
                    self.stats['retries'] += 1
                    continue
                
                if response.status_code == 200:
                    self.stats['successful'] += 1
                    return response
                    
            except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as e:
                self.logger.error(f"Erreur tentative {attempt+1}: {e}")
                self.adaptive_delay(attempt)
                self.stats['retries'] += 1
                
        self.stats['failed'] += 1
        return None
    
    def scrape(self):
        """Scraping résilient"""
        self.stats['start_time'] = datetime.now().isoformat()
        self.logger.info("🚀 Démarrage")
        
        current_url = self.base_url + 'catalogue/page-1.html'
        page = 1
        
        try:
            while current_url:
                self.logger.info(f"\nPage {page}...")
                
                response = self.intelligent_retry(current_url)
                if not response:
                    break
                
                soup = BeautifulSoup(response.content, 'html.parser')
                books = soup.find_all('article', class_='product_pod')
                
                for book in books:
                    try:
                        title = book.find('h3').find('a')['title']
                        price = float(book.find('p', class_='price_color').get_text().replace('£', ''))
                        
                        self.books.append({'title': title, 'price': price})
                    except Exception as e:
                        self.logger.error(f"Erreur livre: {e}")
                
                if page % 5 == 0:
                    self.save_checkpoint()
                
                # Performance
                sr = (self.stats['successful'] / self.stats['total_requests'] * 100) if self.stats['total_requests'] > 0 else 0
                self.logger.info(f"  📊 {self.stats['successful']}/{self.stats['total_requests']} ({sr:.1f}%)")
                
                next_button = soup.find('li', class_='next')
                if next_button:
                    next_page = next_button.find('a')['href']
                    current_url = self.base_url + 'catalogue/' + next_page
                    page += 1
                    self.adaptive_delay()
                else:
                    break
                    
        except KeyboardInterrupt:
            self.logger.warning("\n⚠️  Interruption")
            self.save_checkpoint()
            
        finally:
            self.save_final()
            self.report()
    
    def save_final(self):
        """Sauvegarde finale"""
        filename = f'books_resilient_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump({'stats': self.stats, 'books': self.books}, f, indent=2)
        self.logger.info(f"\n✓ Final: {filename}")
    
    def report(self):
        """Rapport final"""
        print("\n" + "="*70)
        print("📊 RAPPORT FINAL")
        print("="*70)
        print(f"\n📚 Livres: {len(self.books)}")
        print(f"🌐 Requêtes: {self.stats['total_requests']}")
        print(f"✓ Succès: {self.stats['successful']}")
        print(f"❌ Échecs: {self.stats['failed']}")
        print(f"🔄 Retries: {self.stats['retries']}")

if __name__ == "__main__":
    scraper = ResilientScraper()
    scraper.scrape()
