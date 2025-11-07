"""
Exercice 8 : Scraping multi-sources
Sites : Books, Quotes, Fake Jobs
"""

import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

class MultiSourceScraper:
    def __init__(self):
        self.sources = {
            'books': {
                'url': 'https://books.toscrape.com/',
                'scraper': self.scrape_books,
                'data': []
            },
            'quotes': {
                'url': 'http://quotes.toscrape.com/',
                'scraper': self.scrape_quotes,
                'data': []
            },
            'jobs': {
                'url': 'https://realpython.github.io/fake-jobs/',
                'scraper': self.scrape_jobs,
                'data': []
            }
        }
        
        self.performance = {}
    
    def scrape_books(self, url):
        """Scrape books"""
        print("  📚 Scraping Books...")
        start = datetime.now()
        
        try:
            response = requests.get(url)
            soup = BeautifulSoup(response.content, 'html.parser')
            books = soup.find_all('article', class_='product_pod')[:10]  # Limite
            
            data = []
            for book in books:
                title = book.find('h3').find('a')['title']
                price = book.find('p', class_='price_color').get_text()
                
                data.append({
                    'source': 'books',
                    'type': 'book',
                    'title': title,
                    'price': price
                })
            
            duration = (datetime.now() - start).total_seconds()
            return {'success': True, 'count': len(data), 'duration': duration, 'data': data}
            
        except Exception as e:
            duration = (datetime.now() - start).total_seconds()
            return {'success': False, 'error': str(e), 'duration': duration, 'data': []}
    
    def scrape_quotes(self, url):
        """Scrape quotes"""
        print("  💬 Scraping Quotes...")
        start = datetime.now()
        
        try:
            response = requests.get(url)
            soup = BeautifulSoup(response.content, 'html.parser')
            quotes = soup.find_all('div', class_='quote')[:10]
            
            data = []
            for quote in quotes:
                text = quote.find('span', class_='text').get_text(strip=True)
                author = quote.find('small', class_='author').get_text(strip=True)
                
                data.append({
                    'source': 'quotes',
                    'type': 'quote',
                    'text': text,
                    'author': author
                })
            
            duration = (datetime.now() - start).total_seconds()
            return {'success': True, 'count': len(data), 'duration': duration, 'data': data}
            
        except Exception as e:
            duration = (datetime.now() - start).total_seconds()
            return {'success': False, 'error': str(e), 'duration': duration, 'data': []}
    
    def scrape_jobs(self, url):
        """Scrape jobs"""
        print("  💼 Scraping Jobs...")
        start = datetime.now()
        
        try:
            response = requests.get(url)
            soup = BeautifulSoup(response.content, 'html.parser')
            jobs = soup.find_all('div', class_='card-content')[:10]
            
            data = []
            for job in jobs:
                title_tag = job.find('h2', class_='title')
                company_tag = job.find('h3', class_='company')
                
                if title_tag and company_tag:
                    data.append({
                        'source': 'jobs',
                        'type': 'job',
                        'title': title_tag.get_text(strip=True),
                        'company': company_tag.get_text(strip=True)
                    })
            
            duration = (datetime.now() - start).total_seconds()
            return {'success': True, 'count': len(data), 'duration': duration, 'data': data}
            
        except Exception as e:
            duration = (datetime.now() - start).total_seconds()
            return {'success': False, 'error': str(e), 'duration': duration, 'data': []}
    
    def scrape_sequential(self):
        """Scraping séquentiel"""
        print("\n🔄 MODE SÉQUENTIEL")
        print("="*70)
        
        start_total = datetime.now()
        
        for source_name, source_info in self.sources.items():
            result = source_info['scraper'](source_info['url'])
            source_info['data'] = result['data']
            self.performance[f'{source_name}_sequential'] = result
        
        duration_total = (datetime.now() - start_total).total_seconds()
        self.performance['sequential_total'] = duration_total
        
        print(f"\n✓ Temps total: {duration_total:.2f}s")
    
    def scrape_parallel(self):
        """Scraping parallèle"""
        print("\n⚡ MODE PARALLÈLE")
        print("="*70)
        
        start_total = datetime.now()
        
        with ThreadPoolExecutor(max_workers=3) as executor:
            futures = {
                executor.submit(source_info['scraper'], source_info['url']): source_name
                for source_name, source_info in self.sources.items()
            }
            
            for future in as_completed(futures):
                source_name = futures[future]
                result = future.result()
                self.sources[source_name]['data'] = result['data']
                self.performance[f'{source_name}_parallel'] = result
        
        duration_total = (datetime.now() - start_total).total_seconds()
        self.performance['parallel_total'] = duration_total
        
        print(f"\n✓ Temps total: {duration_total:.2f}s")
    
    def compare_performance(self):
        """Compare les performances"""
        print("\n📊 COMPARAISON DES PERFORMANCES")
        print("="*70)
        
        seq_time = self.performance.get('sequential_total', 0)
        par_time = self.performance.get('parallel_total', 0)
        
        if seq_time and par_time:
            speedup = seq_time / par_time
            print(f"\n⏱️  Temps séquentiel: {seq_time:.2f}s")
            print(f"⏱️  Temps parallèle: {par_time:.2f}s")
            print(f"🚀 Accélération: {speedup:.2f}x")
            print(f"📈 Gain: {(seq_time-par_time)/seq_time*100:.1f}%")
        
        print("\n📋 Détails par source:")
        for source_name in self.sources:
            seq = self.performance.get(f'{source_name}_sequential', {})
            par = self.performance.get(f'{source_name}_parallel', {})
            
            print(f"\n  {source_name.upper()}:")
            print(f"    Séquentiel: {seq.get('duration', 0):.2f}s - {seq.get('count', 0)} items")
            print(f"    Parallèle:  {par.get('duration', 0):.2f}s - {par.get('count', 0)} items")
    
    def aggregate_data(self):
        """Agrège toutes les données"""
        print("\n📦 AGRÉGATION DES DONNÉES")
        print("="*70)
        
        all_data = []
        for source_name, source_info in self.sources.items():
            all_data.extend(source_info['data'])
            print(f"  • {source_name}: {len(source_info['data'])} items")
        
        print(f"\n✓ Total: {len(all_data)} items agrégés")
        return all_data
    
    def export_unified(self):
        """Export unifié"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'multi_source_{timestamp}.json'
        
        unified_data = {
            'metadata': {
                'timestamp': timestamp,
                'sources': list(self.sources.keys()),
                'performance': self.performance
            },
            'data': self.aggregate_data()
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(unified_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ Export: {filename}")

if __name__ == "__main__":
    print("="*70)
    print("🌐 SCRAPING MULTI-SOURCES")
    print("="*70)
    
    scraper = MultiSourceScraper()
    
    # Test séquentiel
    scraper.scrape_sequential()
    
    # Test parallèle
    scraper.scrape_parallel()
    
    # Comparaison
    scraper.compare_performance()
    
    # Export
    scraper.export_unified()
