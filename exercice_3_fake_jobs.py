"""
Exercice 3 : Fake Jobs - Filtres avancés
Site : https://realpython.github.io/fake-jobs/
"""

import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime
import re

def scrape_jobs(filter_keyword='Python'):
    """Scrape les offres d'emploi"""
    url = 'https://realpython.github.io/fake-jobs/'
    
    print(f"🔍 Scraping jobs (filtre: '{filter_keyword}')...\n")
    
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    jobs = []
    seen = set()
    
    for card in soup.find_all('div', class_='card-content'):
        title = card.find('h2', class_='title').get_text(strip=True) if card.find('h2', class_='title') else ''
        company = card.find('h3', class_='company').get_text(strip=True) if card.find('h3', class_='company') else ''
        location = card.find('p', class_='location').get_text(strip=True) if card.find('p', class_='location') else ''
        date = card.find('time').get_text(strip=True) if card.find('time') else ''
        desc = card.find('p', class_='is-small').get_text(strip=True) if card.find('p', class_='is-small') else ''
        
        # Filtre
        if filter_keyword and filter_keyword.lower() not in (title + desc).lower():
            continue
        
        # Détection doublons
        job_id = f"{title}_{company}_{location}"
        if job_id in seen:
            print(f"  ⚠️  Doublon: {title}")
            continue
        seen.add(job_id)
        
        # Type de contrat
        contract_type = 'Senior' if 'senior' in title.lower() else 'Junior' if 'junior' in title.lower() else 'Standard'
        
        jobs.append({
            'title': title,
            'company': company,
            'location': location.title(),
            'date': re.sub(r'\s+', ' ', date),
            'description': desc,
            'contract_type': contract_type
        })
        
        print(f"  ✓ {title} @ {company}")
    
    print(f"\n✓ {len(jobs)} offres extraites")
    
    # Statistiques
    print("\n📊 STATISTIQUES:")
    
    cities = {}
    for job in jobs:
        cities[job['location']] = cities.get(job['location'], 0) + 1
    
    print("\n🏙️  Par ville:")
    for city, count in sorted(cities.items(), key=lambda x: x[1], reverse=True):
        print(f"  {city}: {count}")
    
    contracts = {}
    for job in jobs:
        contracts[job['contract_type']] = contracts.get(job['contract_type'], 0) + 1
    
    print("\n📋 Par type:")
    for contract, count in sorted(contracts.items(), key=lambda x: x[1], reverse=True):
        print(f"  {contract}: {count}")
    
    # Sauvegarde CSV
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'jobs_{filter_keyword.lower()}_{timestamp}.csv'
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['title', 'company', 'location', 'date', 'description', 'contract_type'])
        writer.writeheader()
        writer.writerows(jobs)
    
    print(f"\n✓ Sauvegardé: {filename}")

if __name__ == "__main__":
    scrape_jobs('Python')
