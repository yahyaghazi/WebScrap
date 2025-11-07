"""
Exercice 9 : Authentification et sessions
Site : http://quotes.toscrape.com/login
"""

import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime

class AuthenticationScraper:
    def __init__(self):
        self.base_url = 'http://quotes.toscrape.com'
        self.login_url = f'{self.base_url}/login'
        self.session = requests.Session()
        self.is_authenticated = False
        self.quotes = []
    
    def get_csrf_token(self):
        """Récupère le token CSRF"""
        try:
            response = self.session.get(self.login_url)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            csrf_input = soup.find('input', {'name': 'csrf_token'})
            if csrf_input:
                return csrf_input.get('value')
            
            return None
        except Exception as e:
            print(f"Erreur récupération CSRF: {e}")
            return None
    
    def login(self, username='admin', password='admin'):
        """Authentification"""
        print("🔐 AUTHENTIFICATION")
        print("="*70)
        
        try:
            # Récupérer le token CSRF
            csrf_token = self.get_csrf_token()
            
            if not csrf_token:
                print("❌ Impossible de récupérer le token CSRF")
                return False
            
            # Données de connexion
            login_data = {
                'csrf_token': csrf_token,
                'username': username,
                'password': password
            }
            
            # Tenter la connexion
            response = self.session.post(self.login_url, data=login_data)
            
            # Vérifier le succès
            if response.url != self.login_url:  # Redirection = succès
                self.is_authenticated = True
                print(f"✓ Connecté en tant que '{username}'")
                print(f"✓ Session ID: {list(self.session.cookies.keys())}")
                return True
            else:
                print("❌ Échec de la connexion")
                return False
                
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return False
    
    def check_session(self):
        """Vérifie si la session est active"""
        try:
            response = self.session.get(self.base_url)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Chercher un indicateur d'authentification
            logout_link = soup.find('a', href='/logout')
            
            if logout_link:
                print("✓ Session active")
                return True
            else:
                print("⚠️  Session inactive")
                return False
                
        except Exception as e:
            print(f"Erreur vérification: {e}")
            return False
    
    def scrape_protected_content(self):
        """Scrape le contenu protégé"""
        print("\n📚 SCRAPING CONTENU PROTÉGÉ")
        print("="*70)
        
        if not self.is_authenticated:
            print("❌ Non authentifié")
            return
        
        try:
            response = self.session.get(self.base_url)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            quote_blocks = soup.find_all('div', class_='quote')
            
            for block in quote_blocks:
                text = block.find('span', class_='text').get_text(strip=True)
                author = block.find('small', class_='author').get_text(strip=True)
                
                tags = [tag.get_text(strip=True) for tag in block.find_all('a', class_='tag')]
                
                self.quotes.append({
                    'text': text,
                    'author': author,
                    'tags': tags
                })
            
            print(f"✓ {len(self.quotes)} citations extraites")
            
        except Exception as e:
            print(f"❌ Erreur: {e}")
    
    def refresh_session(self):
        """Rafraîchit la session"""
        print("\n🔄 RAFRAÎCHISSEMENT SESSION")
        print("="*70)
        
        # Vérifier d'abord
        if not self.check_session():
            print("  Reconnexion nécessaire...")
            return self.login()
        
        print("  Session toujours valide")
        return True
    
    def logout(self):
        """Déconnexion"""
        print("\n🚪 DÉCONNEXION")
        print("="*70)
        
        try:
            logout_url = f'{self.base_url}/logout'
            response = self.session.get(logout_url)
            
            self.is_authenticated = False
            self.session.cookies.clear()
            
            print("✓ Déconnecté")
            print("✓ Cookies effacés")
            
        except Exception as e:
            print(f"Erreur déconnexion: {e}")
    
    def save_session_info(self):
        """Sauvegarde les infos de session"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'session_data_{timestamp}.json'
        
        session_data = {
            'timestamp': timestamp,
            'authenticated': self.is_authenticated,
            'cookies': {k: v for k, v in self.session.cookies.items()},
            'quotes_count': len(self.quotes),
            'quotes': self.quotes
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(session_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ Session sauvegardée: {filename}")
    
    def demonstrate_full_flow(self):
        """Démontre le flux complet"""
        print("\n" + "="*70)
        print("🎭 DÉMONSTRATION COMPLÈTE")
        print("="*70 + "\n")
        
        # 1. Login
        if not self.login():
            print("\n❌ Impossible de continuer sans authentification")
            return
        
        # 2. Vérifier la session
        self.check_session()
        
        # 3. Scraper le contenu
        self.scrape_protected_content()
        
        # 4. Rafraîchir
        self.refresh_session()
        
        # 5. Sauvegarder
        self.save_session_info()
        
        # 6. Logout
        self.logout()
        
        # 7. Vérifier après logout
        self.check_session()

class CookieManager:
    """Gestionnaire de cookies"""
    
    @staticmethod
    def save_cookies(session, filename='cookies.json'):
        """Sauvegarde les cookies"""
        cookies = {k: v for k, v in session.cookies.items()}
        with open(filename, 'w') as f:
            json.dump(cookies, f, indent=2)
        print(f"✓ Cookies sauvegardés: {filename}")
    
    @staticmethod
    def load_cookies(session, filename='cookies.json'):
        """Charge les cookies"""
        try:
            with open(filename, 'r') as f:
                cookies = json.load(f)
                for key, value in cookies.items():
                    session.cookies.set(key, value)
            print(f"✓ Cookies chargés: {filename}")
            return True
        except FileNotFoundError:
            print("⚠️  Fichier de cookies introuvable")
            return False

if __name__ == "__main__":
    print("="*70)
    print("🔐 AUTHENTIFICATION ET GESTION DE SESSIONS")
    print("="*70)
    print("\nFonctionnalités:")
    print("  • Authentification complète")
    print("  • Gestion de session")
    print("  • Récupération token CSRF")
    print("  • Rafraîchissement auto")
    print("  • Gestion des cookies")
    print("  • Logout propre")
    print("\n")
    
    # Test complet
    scraper = AuthenticationScraper()
    scraper.demonstrate_full_flow()
    
    print("\n" + "="*70)
    print("✓ DÉMONSTRATION TERMINÉE")
    print("="*70)
