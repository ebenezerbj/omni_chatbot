"""
Web Scraper Service for Bank Website Content
Fetches and processes content from bank website URLs to enhance chatbot responses
"""

import requests
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin, urlparse
import time
from typing import Dict, List, Optional, Set
import logging
from datetime import datetime, timedelta
import hashlib
import json

class WebScraperService:
    """Service to scrape and process bank website content"""
    
    def __init__(self):
        self.base_urls = []
        self.scraped_content = {}
        self.last_scraped = {}
        self.cache_duration = timedelta(hours=1)  # Cache for 1 hour
        self.max_pages = 50  # Limit pages to scrape
        self.visited_urls = set()
        
        # Configure headers to appear as a normal browser
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }
        
        self.logger = logging.getLogger(__name__)
    
    def add_bank_urls(self, urls: List[str]):
        """Add bank website URLs to scrape"""
        self.base_urls.extend(urls)
        self.logger.info(f"Added {len(urls)} URLs to scraping list")
    
    def scrape_url(self, url: str) -> Dict:
        """Scrape content from a single URL"""
        try:
            # Check cache first
            cache_key = hashlib.md5(url.encode()).hexdigest()
            if self._is_cached_valid(cache_key):
                return self.scraped_content[cache_key]
            
            self.logger.info(f"Scraping URL: {url}")
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract relevant content
            content = self._extract_content(soup, url)
            
            # Cache the content
            self.scraped_content[cache_key] = content
            self.last_scraped[cache_key] = datetime.now()
            
            # Small delay to be respectful
            time.sleep(1)
            
            return content
            
        except Exception as e:
            self.logger.error(f"Error scraping {url}: {e}")
            return {
                'url': url,
                'title': '',
                'content': '',
                'links': [],
                'error': str(e)
            }
    
    def _extract_content(self, soup: BeautifulSoup, url: str) -> Dict:
        """Extract relevant content from BeautifulSoup object"""
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "footer", "header"]):
            script.decompose()
        
        # Extract title
        title = ""
        if soup.title:
            title = soup.title.string.strip() if soup.title.string else ""
        
        # Extract main content
        content_selectors = [
            'main', '.main-content', '#main', '.content',
            'article', '.article', '#content', '.page-content',
            '.product-info', '.service-details', '.about-section'
        ]
        
        main_content = ""
        for selector in content_selectors:
            content_elem = soup.select_one(selector)
            if content_elem:
                main_content = content_elem.get_text(separator=' ', strip=True)
                break
        
        # If no main content found, get body text (filtered)
        if not main_content:
            body = soup.find('body')
            if body:
                # Remove unwanted elements
                for unwanted in body.find_all(['nav', 'footer', 'header', 'aside', '.advertisement']):
                    unwanted.decompose()
                main_content = body.get_text(separator=' ', strip=True)
        
        # Clean and normalize content
        content = self._clean_text(main_content)
        
        # Extract important links
        links = self._extract_links(soup, url)
        
        # Extract structured data
        structured_data = self._extract_structured_data(soup)
        
        return {
            'url': url,
            'title': title,
            'content': content,
            'links': links,
            'structured_data': structured_data,
            'scraped_at': datetime.now().isoformat(),
            'content_hash': hashlib.md5(content.encode()).hexdigest()
        }
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize text content"""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove common noise
        noise_patterns = [
            r'Cookie Policy.*?(?=\.|$)',
            r'Privacy Policy.*?(?=\.|$)',
            r'Terms and Conditions.*?(?=\.|$)',
            r'All rights reserved.*?(?=\.|$)',
            r'Copyright.*?(?=\.|$)',
            r'Subscribe to.*?(?=\.|$)',
            r'Follow us.*?(?=\.|$)'
        ]
        
        for pattern in noise_patterns:
            text = re.sub(pattern, '', text, flags=re.IGNORECASE)
        
        return text.strip()
    
    def _extract_links(self, soup: BeautifulSoup, base_url: str) -> List[Dict]:
        """Extract relevant internal links"""
        links = []
        for a_tag in soup.find_all('a', href=True):
            href = a_tag['href']
            full_url = urljoin(base_url, href)
            
            # Filter for relevant banking-related links
            if self._is_relevant_link(full_url, a_tag.get_text(strip=True)):
                links.append({
                    'url': full_url,
                    'text': a_tag.get_text(strip=True),
                    'title': a_tag.get('title', '')
                })
        
        return links[:20]  # Limit to 20 most relevant links
    
    def _is_relevant_link(self, url: str, text: str) -> bool:
        """Check if link is relevant to banking services"""
        relevant_keywords = [
            'loan', 'account', 'service', 'product', 'rate', 'fee',
            'branch', 'atm', 'contact', 'about', 'policy', 'terms',
            'savings', 'checking', 'credit', 'mortgage', 'personal',
            'business', 'investment', 'insurance', 'card', 'online',
            'mobile', 'security', 'help', 'support', 'faq'
        ]
        
        url_lower = url.lower()
        text_lower = text.lower()
        
        # Check if URL or link text contains banking keywords
        for keyword in relevant_keywords:
            if keyword in url_lower or keyword in text_lower:
                return True
        
        # Exclude common non-content links
        exclude_patterns = [
            'javascript:', 'mailto:', 'tel:', '#',
            'facebook.com', 'twitter.com', 'linkedin.com',
            'instagram.com', 'youtube.com', 'download',
            '.pdf', '.doc', '.xlsx', 'careers', 'jobs'
        ]
        
        for pattern in exclude_patterns:
            if pattern in url_lower:
                return False
        
        return True
    
    def _extract_structured_data(self, soup: BeautifulSoup) -> Dict:
        """Extract structured data like contact info, hours, etc."""
        structured_data = {}
        
        # Extract contact information
        phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        
        text_content = soup.get_text()
        
        phones = re.findall(phone_pattern, text_content)
        emails = re.findall(email_pattern, text_content)
        
        if phones:
            structured_data['phones'] = list(set(phones[:5]))
        if emails:
            structured_data['emails'] = list(set(emails[:5]))
        
        return structured_data
    
    def _is_cached_valid(self, cache_key: str) -> bool:
        """Check if cached content is still valid"""
        if cache_key not in self.scraped_content:
            return False
        
        last_scraped = self.last_scraped.get(cache_key)
        if not last_scraped:
            return False
        
        return datetime.now() - last_scraped < self.cache_duration
    
    def scrape_bank_website(self, max_pages: Optional[int] = None) -> Dict:
        """Scrape all configured bank website URLs"""
        if not self.base_urls:
            return {'error': 'No URLs configured for scraping'}
        
        max_pages = max_pages or self.max_pages
        scraped_data = {
            'pages': [],
            'summary': {},
            'scraped_at': datetime.now().isoformat()
        }
        
        pages_scraped = 0
        
        for base_url in self.base_urls:
            if pages_scraped >= max_pages:
                break
            
            try:
                # Scrape main page
                content = self.scrape_url(base_url)
                scraped_data['pages'].append(content)
                pages_scraped += 1
                
                # Optionally scrape linked pages
                for link in content.get('links', [])[:10]:  # Limit to 10 links per page
                    if pages_scraped >= max_pages:
                        break
                    
                    link_url = link['url']
                    if link_url not in self.visited_urls:
                        self.visited_urls.add(link_url)
                        linked_content = self.scrape_url(link_url)
                        scraped_data['pages'].append(linked_content)
                        pages_scraped += 1
                
            except Exception as e:
                self.logger.error(f"Error scraping {base_url}: {e}")
        
        # Generate summary
        scraped_data['summary'] = {
            'total_pages': len(scraped_data['pages']),
            'successful_scrapes': len([p for p in scraped_data['pages'] if not p.get('error')]),
            'total_content_length': sum(len(p.get('content', '')) for p in scraped_data['pages']),
            'unique_urls': len(set(p['url'] for p in scraped_data['pages']))
        }
        
        return scraped_data
    
    def search_scraped_content(self, query: str, limit: int = 5) -> List[Dict]:
        """Search through scraped content for relevant information"""
        results = []
        query_lower = query.lower()
        
        for cache_key, content in self.scraped_content.items():
            if content.get('error'):
                continue
            
            # Calculate relevance score
            relevance = 0
            content_text = content.get('content', '').lower()
            title_text = content.get('title', '').lower()
            
            # Title matches are more important
            if query_lower in title_text:
                relevance += 0.5
            
            # Content matches
            query_words = query_lower.split()
            for word in query_words:
                if word in content_text:
                    relevance += content_text.count(word) * 0.1
            
            if relevance > 0:
                # Extract relevant snippet
                snippet = self._extract_relevant_snippet(content_text, query_lower)
                
                results.append({
                    'url': content['url'],
                    'title': content['title'],
                    'snippet': snippet,
                    'relevance': relevance,
                    'scraped_at': content.get('scraped_at', '')
                })
        
        # Sort by relevance
        results.sort(key=lambda x: x['relevance'], reverse=True)
        return results[:limit]
    
    def _extract_relevant_snippet(self, content: str, query: str, snippet_length: int = 300) -> str:
        """Extract a relevant snippet from content around the query"""
        query_pos = content.find(query)
        if query_pos == -1:
            return content[:snippet_length] + "..." if len(content) > snippet_length else content
        
        # Get context around the query
        start = max(0, query_pos - snippet_length // 2)
        end = min(len(content), query_pos + snippet_length // 2)
        
        snippet = content[start:end]
        
        # Add ellipsis if needed
        if start > 0:
            snippet = "..." + snippet
        if end < len(content):
            snippet = snippet + "..."
        
        return snippet
    
    def get_cached_content_summary(self) -> Dict:
        """Get summary of cached content"""
        total_pages = len(self.scraped_content)
        total_content = sum(len(c.get('content', '')) for c in self.scraped_content.values())
        
        return {
            'total_cached_pages': total_pages,
            'total_content_length': total_content,
            'cache_hits': len([k for k, v in self.last_scraped.items() if self._is_cached_valid(k)]),
            'configured_urls': len(self.base_urls),
            'last_scrape': max(self.last_scraped.values()) if self.last_scraped else None
        }
