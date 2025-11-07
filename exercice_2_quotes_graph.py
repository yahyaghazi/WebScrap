"""
Exercice 2 : Quotes to Scrape - Graphe de données
Site : http://quotes.toscrape.com/
"""

import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
import time

class QuotesScraper:
    def __init__(self):
        self.base_url = 'http://quotes.toscrape.com'
        self.cache = {}
        self.quotes = []
        self.authors = {}
        
    def get_author_details(self, author_url):
        """Extrait les détails d'un auteur avec cache"""
        if author_url in self.cache:
            return self.cache[author_url]
        
        try:
            url = self.base_url + author_url
            response = requests.get(url)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            name = soup.find('h3', class_='author-title').get_text(strip=True)
            born_date = soup.find('span', class_='author-born-date')
            born_location = soup.find('span', class_='author-born-location')
            bio = soup.find('div', class_='author-description')
            
            author_data = {
                'name': name,
                'birth_date': born_date.get_text(strip=True) if born_date else 'N/A',
                'birth_place': born_location.get_text(strip=True) if born_location else 'N/A',
                'biography': bio.get_text(strip=True) if bio else 'N/A'
            }
            
            self.cache[author_url] = author_data
            return author_data
        except:
            return None
    
    def scrape_all(self):
        """Scrape toutes les pages"""
        print("🚀 Scraping quotes...\n")
        
        current_url = self.base_url
        page = 1
        
        while current_url:
            print(f"Page {page}...")
            
            response = requests.get(current_url)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            quote_blocks = soup.find_all('div', class_='quote')
            
            for block in quote_blocks:
                text = block.find('span', class_='text').get_text(strip=True)
                author_name = block.find('small', class_='author').get_text(strip=True)
                author_link = block.find('a')['href']
                tags = [tag.get_text(strip=True) for tag in block.find_all('a', class_='tag')]
                
                author_details = self.get_author_details(author_link)
                time.sleep(0.3)
                
                if author_details:
                    author_id = author_name.lower().replace(' ', '_')
                    self.authors[author_id] = author_details
                    
                    self.quotes.append({
                        'id': len(self.quotes),
                        'text': text,
                        'author_id': author_id,
                        'author_name': author_name,
                        'tags': tags
                    })
            
            next_button = soup.find('li', class_='next')
            if next_button:
                current_url = self.base_url + next_button.find('a')['href']
                page += 1
                time.sleep(0.5)
            else:
                break
        
        print(f"\n✓ {len(self.quotes)} citations")
        print(f"✓ {len(self.authors)} auteurs")
    
    def analyze(self):
        """Analyse les auteurs les plus cités"""
        print("\n📊 TOP 10 AUTEURS:")
        author_counts = {}
        for quote in self.quotes:
            author_id = quote['author_id']
            author_counts[author_id] = author_counts.get(author_id, 0) + 1
        
        for i, (author_id, count) in enumerate(sorted(author_counts.items(), key=lambda x: x[1], reverse=True)[:10], 1):
            print(f"  {i}. {self.authors[author_id]['name']}: {count} citations")
    
    def export_json(self):
        """Export JSON"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'quotes_graph_{timestamp}.json'
        
        data = {
            'metadata': {
                'total_quotes': len(self.quotes),
                'total_authors': len(self.authors)
            },
            'quotes': self.quotes,
            'authors': self.authors
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ Sauvegardé: {filename}")
    
    def export_graphml(self):
        """Export GraphML"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'quotes_graph_{timestamp}.graphml'
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
            f.write('<graphml xmlns="http://graphml.graphdrawing.org/xmlns">\n')
            f.write('  <graph id="G" edgedefault="directed">\n')
            
            for quote in self.quotes:
                f.write(f'    <node id="q{quote["id"]}"/>\n')
            for author_id in self.authors:
                f.write(f'    <node id="a_{author_id}"/>\n')
            
            for quote in self.quotes:
                f.write(f'    <edge source="q{quote["id"]}" target="a_{quote["author_id"]}"/>\n')
            
            f.write('  </graph>\n')
            f.write('</graphml>\n')
        
        print(f"✓ GraphML: {filename}")

if __name__ == "__main__":
    scraper = QuotesScraper()
    scraper.scrape_all()
    scraper.analyze()
    scraper.export_json()
    scraper.export_graphml()
