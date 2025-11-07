"""
Exercice 7 : Pipeline de data cleaning
Site : https://books.toscrape.com/
"""

import requests
from bs4 import BeautifulSoup
import json
import re
from datetime import datetime

class DataCleaningPipeline:
    def __init__(self):
        self.base_url = 'https://books.toscrape.com/'
        self.raw_books = []
        self.cleaned_books = []
        self.quality_report = {
            'total_records': 0,
            'cleaned_records': 0,
            'anomalies': [],
            'missing_values': {},
            'corrections': []
        }
    
    def scrape_data(self):
        """Scrape données brutes"""
        print("Scraping données brutes...\n")
        
        response = requests.get(self.base_url)
        soup = BeautifulSoup(response.content, 'html.parser')
        books = soup.find_all('article', class_='product_pod')
        
        for book in books:
            try:
                title = book.find('h3').find('a')['title']
                price = book.find('p', class_='price_color').get_text()
                rating = book.find('p', class_='star-rating')['class'][1]
                availability = book.find('p', class_='instock availability').get_text()
                
                self.raw_books.append({
                    'title': title,
                    'price': price,
                    'rating': rating,
                    'availability': availability
                })
            except Exception as e:
                print(f"  Erreur: {e}")
        
        self.quality_report['total_records'] = len(self.raw_books)
        print(f"✓ {len(self.raw_books)} livres bruts")
    
    def clean_price(self, price_text):
        """Nettoie le prix"""
        try:
            # Enlever symboles et espaces
            cleaned = re.sub(r'[^\d.]', '', price_text)
            return float(cleaned)
        except:
            self.quality_report['anomalies'].append(f"Prix invalide: {price_text}")
            return None
    
    def standardize_rating(self, rating_text):
        """Standardise la note"""
        rating_map = {
            'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5
        }
        return rating_map.get(rating_text, 0)
    
    def clean_title(self, title):
        """Nettoie le titre"""
        # Enlever espaces multiples
        title = re.sub(r'\s+', ' ', title)
        # Trim
        title = title.strip()
        # Enlever caractères spéciaux
        title = re.sub(r'[^\w\s\-\']', '', title)
        return title
    
    def parse_availability(self, availability_text):
        """Parse la disponibilité"""
        availability_text = availability_text.strip()
        if 'in stock' in availability_text.lower():
            match = re.search(r'(\d+)', availability_text)
            return int(match.group(1)) if match else 1
        return 0
    
    def validate_record(self, record):
        """Valide un enregistrement"""
        issues = []
        
        if not record.get('title'):
            issues.append('Titre manquant')
        
        if record.get('price') is None:
            issues.append('Prix manquant')
        elif record['price'] < 0:
            issues.append('Prix négatif')
        elif record['price'] > 100:
            issues.append('Prix anormalement élevé')
        
        if record.get('rating') == 0:
            issues.append('Note invalide')
        
        return issues
    
    def impute_missing_values(self, record):
        """Imputation des valeurs manquantes"""
        if record.get('price') is None:
            # Utiliser le prix médian
            valid_prices = [b['price'] for b in self.cleaned_books if b.get('price')]
            if valid_prices:
                median_price = sorted(valid_prices)[len(valid_prices)//2]
                record['price'] = median_price
                self.quality_report['corrections'].append(f"Prix imputé pour '{record['title']}'")
        
        return record
    
    def detect_anomalies(self):
        """Détection automatique d'anomalies"""
        print("\n🔍 DÉTECTION D'ANOMALIES")
        print("="*70)
        
        prices = [b['price'] for b in self.cleaned_books if b.get('price')]
        mean_price = sum(prices) / len(prices)
        std_price = (sum((p - mean_price)**2 for p in prices) / len(prices))**0.5
        
        anomalies_count = 0
        for book in self.cleaned_books:
            if book.get('price'):
                z_score = abs(book['price'] - mean_price) / std_price
                if z_score > 3:
                    anomalies_count += 1
                    print(f"  ⚠️  Prix anormal: {book['title'][:50]} - £{book['price']}")
        
        print(f"\n  Total anomalies: {anomalies_count}")
    
    def clean_pipeline(self):
        """Pipeline complet de nettoyage"""
        print("\n🧹 NETTOYAGE DES DONNÉES")
        print("="*70)
        
        for raw_book in self.raw_books:
            cleaned_book = {
                'title': self.clean_title(raw_book['title']),
                'price': self.clean_price(raw_book['price']),
                'rating': self.standardize_rating(raw_book['rating']),
                'stock': self.parse_availability(raw_book['availability'])
            }
            
            # Validation
            issues = self.validate_record(cleaned_book)
            if issues:
                self.quality_report['anomalies'].extend(issues)
            
            # Imputation
            cleaned_book = self.impute_missing_values(cleaned_book)
            
            self.cleaned_books.append(cleaned_book)
        
        self.quality_report['cleaned_records'] = len(self.cleaned_books)
        print(f"\n✓ {len(self.cleaned_books)} enregistrements nettoyés")
    
    def generate_quality_report(self):
        """Génère un rapport de qualité"""
        print("\n📊 RAPPORT DE QUALITÉ")
        print("="*70)
        
        print(f"\n📈 Statistiques:")
        print(f"  • Total enregistrements: {self.quality_report['total_records']}")
        print(f"  • Nettoyés: {self.quality_report['cleaned_records']}")
        print(f"  • Taux de complétude: {self.quality_report['cleaned_records']/self.quality_report['total_records']*100:.1f}%")
        
        print(f"\n⚠️  Anomalies détectées: {len(self.quality_report['anomalies'])}")
        for anomaly in self.quality_report['anomalies'][:10]:
            print(f"  • {anomaly}")
        
        print(f"\n🔧 Corrections appliquées: {len(self.quality_report['corrections'])}")
        for correction in self.quality_report['corrections'][:5]:
            print(f"  • {correction}")
        
        # Métriques de qualité
        prices = [b['price'] for b in self.cleaned_books if b.get('price')]
        ratings = [b['rating'] for b in self.cleaned_books if b.get('rating')]
        
        print(f"\n📏 Métriques de qualité:")
        print(f"  • Prix valides: {len(prices)}/{len(self.cleaned_books)} ({len(prices)/len(self.cleaned_books)*100:.1f}%)")
        print(f"  • Notes valides: {len(ratings)}/{len(self.cleaned_books)} ({len(ratings)/len(self.cleaned_books)*100:.1f}%)")
        
        if prices:
            print(f"  • Prix moyen: £{sum(prices)/len(prices):.2f}")
            print(f"  • Prix min/max: £{min(prices):.2f} / £{max(prices):.2f}")
    
    def save_results(self):
        """Sauvegarde les résultats"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # Données nettoyées
        filename_clean = f'books_cleaned_{timestamp}.json'
        with open(filename_clean, 'w', encoding='utf-8') as f:
            json.dump(self.cleaned_books, f, indent=2, ensure_ascii=False)
        
        # Rapport de qualité
        filename_report = f'quality_report_{timestamp}.json'
        with open(filename_report, 'w', encoding='utf-8') as f:
            json.dump(self.quality_report, f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ Données: {filename_clean}")
        print(f"✓ Rapport: {filename_report}")

if __name__ == "__main__":
    pipeline = DataCleaningPipeline()
    pipeline.scrape_data()
    pipeline.clean_pipeline()
    pipeline.detect_anomalies()
    pipeline.generate_quality_report()
    pipeline.save_results()
