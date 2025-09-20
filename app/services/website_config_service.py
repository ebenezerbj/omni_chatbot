"""
Website Configuration Service
Manages bank website URLs for scraping and content integration
"""

import json
import os
from typing import List, Dict
from datetime import datetime

class WebsiteConfigService:
    """Service to manage website URLs and scraping configuration"""
    
    def __init__(self, config_file: str = 'website_config.json'):
        self.config_file = config_file
        self.config_path = os.path.join(os.getcwd(), config_file)
        self.default_config = {
            'bank_urls': [],
            'scraping_settings': {
                'max_pages': 20,
                'cache_duration_hours': 1,
                'enabled': True,
                'auto_scrape': False,
                'scrape_frequency_hours': 24
            },
            'last_updated': datetime.now().isoformat(),
            'created_at': datetime.now().isoformat()
        }
        self.config = self._load_config()
    
    def _load_config(self) -> Dict:
        """Load configuration from file"""
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    # Ensure all default keys exist
                    for key, value in self.default_config.items():
                        if key not in config:
                            config[key] = value
                    return config
            else:
                return self.default_config.copy()
        except Exception as e:
            print(f"Error loading website config: {e}")
            return self.default_config.copy()
    
    def _save_config(self):
        """Save configuration to file"""
        try:
            self.config['last_updated'] = datetime.now().isoformat()
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving website config: {e}")
            return False
    
    def add_url(self, url: str, description: str = "") -> bool:
        """Add a new URL to scrape"""
        try:
            # Validate URL format
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
            
            # Check if URL already exists
            existing_urls = [item['url'] for item in self.config['bank_urls']]
            if url in existing_urls:
                return False
            
            url_entry = {
                'url': url,
                'description': description,
                'added_at': datetime.now().isoformat(),
                'enabled': True,
                'last_scraped': None,
                'scrape_success': True
            }
            
            self.config['bank_urls'].append(url_entry)
            return self._save_config()
            
        except Exception as e:
            print(f"Error adding URL: {e}")
            return False
    
    def remove_url(self, url: str) -> bool:
        """Remove a URL from the configuration"""
        try:
            original_count = len(self.config['bank_urls'])
            self.config['bank_urls'] = [
                item for item in self.config['bank_urls'] 
                if item['url'] != url
            ]
            
            if len(self.config['bank_urls']) < original_count:
                return self._save_config()
            return False
            
        except Exception as e:
            print(f"Error removing URL: {e}")
            return False
    
    def update_url_status(self, url: str, success: bool, last_scraped: str = None):
        """Update the scraping status of a URL"""
        try:
            for url_entry in self.config['bank_urls']:
                if url_entry['url'] == url:
                    url_entry['scrape_success'] = success
                    url_entry['last_scraped'] = last_scraped or datetime.now().isoformat()
                    break
            self._save_config()
        except Exception as e:
            print(f"Error updating URL status: {e}")
    
    def toggle_url(self, url: str) -> bool:
        """Toggle URL enabled/disabled status"""
        try:
            for url_entry in self.config['bank_urls']:
                if url_entry['url'] == url:
                    url_entry['enabled'] = not url_entry['enabled']
                    return self._save_config()
            return False
        except Exception as e:
            print(f"Error toggling URL: {e}")
            return False
    
    def get_enabled_urls(self) -> List[str]:
        """Get list of enabled URLs for scraping"""
        return [
            item['url'] for item in self.config['bank_urls']
            if item.get('enabled', True)
        ]
    
    def get_all_urls(self) -> List[Dict]:
        """Get all configured URLs with their metadata"""
        return self.config['bank_urls']
    
    def update_scraping_settings(self, settings: Dict) -> bool:
        """Update scraping configuration settings"""
        try:
            allowed_settings = [
                'max_pages', 'cache_duration_hours', 'enabled', 
                'auto_scrape', 'scrape_frequency_hours'
            ]
            
            for key, value in settings.items():
                if key in allowed_settings:
                    self.config['scraping_settings'][key] = value
            
            return self._save_config()
            
        except Exception as e:
            print(f"Error updating scraping settings: {e}")
            return False
    
    def get_scraping_settings(self) -> Dict:
        """Get current scraping settings"""
        return self.config['scraping_settings'].copy()
    
    def is_scraping_enabled(self) -> bool:
        """Check if web scraping is enabled"""
        return self.config['scraping_settings'].get('enabled', True)
    
    def get_config_summary(self) -> Dict:
        """Get summary of current configuration"""
        enabled_urls = self.get_enabled_urls()
        all_urls = self.get_all_urls()
        
        return {
            'total_urls': len(all_urls),
            'enabled_urls': len(enabled_urls),
            'disabled_urls': len(all_urls) - len(enabled_urls),
            'scraping_enabled': self.is_scraping_enabled(),
            'max_pages': self.config['scraping_settings'].get('max_pages', 20),
            'cache_hours': self.config['scraping_settings'].get('cache_duration_hours', 1),
            'auto_scrape': self.config['scraping_settings'].get('auto_scrape', False),
            'last_updated': self.config.get('last_updated', 'Never'),
            'urls': all_urls
        }
    
    def reset_config(self) -> bool:
        """Reset configuration to defaults"""
        try:
            self.config = self.default_config.copy()
            return self._save_config()
        except Exception as e:
            print(f"Error resetting config: {e}")
            return False

# Example default bank website URLs
EXAMPLE_BANK_URLS = [
    {
        'url': 'https://www.yourbank.com',
        'description': 'Main bank website'
    },
    {
        'url': 'https://www.yourbank.com/products',
        'description': 'Products and services page'
    },
    {
        'url': 'https://www.yourbank.com/loans',
        'description': 'Loan information'
    },
    {
        'url': 'https://www.yourbank.com/accounts',
        'description': 'Account types and features'
    },
    {
        'url': 'https://www.yourbank.com/rates',
        'description': 'Current interest rates'
    },
    {
        'url': 'https://www.yourbank.com/locations',
        'description': 'Branch and ATM locations'
    }
]
