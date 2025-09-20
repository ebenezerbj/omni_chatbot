"""
Demo script to test web scraping and show available information
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.web_scraper_service import WebScraperService
from app.services.website_config_service import WebsiteConfigService
import json
from datetime import datetime

def main():
    print("=" * 60)
    print("WEB SCRAPING INFORMATION DEMO")
    print("Amantin and Kasei Community Bank Ltd")
    print("=" * 60)
    
    # Initialize services
    scraper = WebScraperService()
    config_service = WebsiteConfigService()
    
    # Get configured URLs
    bank_urls = config_service.get_enabled_urls()
    all_urls = config_service.get_all_urls()
    
    print(f"\n1. CONFIGURED URLS ({len(bank_urls)} URLs)")
    print("-" * 40)
    for i, url in enumerate(bank_urls, 1):
        print(f"   {i}. {url}")
    
    if not bank_urls:
        print("   No URLs configured. Using example URLs for demo...")
        # Add some example URLs for demonstration
        example_urls = [
            "https://httpbin.org/html",  # Test HTML page
            "https://example.com"        # Simple example page
        ]
        scraper.add_bank_urls(example_urls)
        bank_urls = example_urls
    else:
        scraper.add_bank_urls(bank_urls)
    
    print(f"\n2. SCRAPING PROCESS")
    print("-" * 40)
    
    # Scrape a single URL to show detailed information
    if bank_urls:
        test_url = bank_urls[0]
        print(f"Scraping: {test_url}")
        
        scraped_data = scraper.scrape_url(test_url)
        
        print(f"\n3. SCRAPED INFORMATION STRUCTURE")
        print("-" * 40)
        
        # Show what information is available
        print(f"✓ URL: {scraped_data.get('url', 'N/A')}")
        print(f"✓ Title: {scraped_data.get('title', 'N/A')}")
        print(f"✓ Content Length: {len(scraped_data.get('content', ''))} characters")
        print(f"✓ Number of Links: {len(scraped_data.get('links', []))}")
        print(f"✓ Structured Data: {list(scraped_data.get('structured_data', {}).keys())}")
        print(f"✓ Scraped At: {scraped_data.get('scraped_at', 'N/A')}")
        print(f"✓ Content Hash: {scraped_data.get('content_hash', 'N/A')}")
        
        if scraped_data.get('error'):
            print(f"✗ Error: {scraped_data['error']}")
        
        print(f"\n4. CONTENT PREVIEW")
        print("-" * 40)
        content = scraped_data.get('content', '')
        if content:
            # Show first 500 characters of content
            preview = content[:500] + "..." if len(content) > 500 else content
            print(f"Content Preview:\n{preview}\n")
        else:
            print("No content extracted.")
        
        print(f"\n5. EXTRACTED LINKS")
        print("-" * 40)
        links = scraped_data.get('links', [])
        if links:
            for i, link in enumerate(links[:10], 1):  # Show first 10 links
                print(f"   {i}. {link.get('text', 'No text')}")
                print(f"      URL: {link.get('url', 'N/A')}")
                if link.get('title'):
                    print(f"      Title: {link['title']}")
                print()
        else:
            print("No relevant links found.")
        
        print(f"\n6. STRUCTURED DATA")
        print("-" * 40)
        structured = scraped_data.get('structured_data', {})
        if structured:
            if 'phones' in structured:
                print(f"Phone Numbers: {structured['phones']}")
            if 'emails' in structured:
                print(f"Email Addresses: {structured['emails']}")
        else:
            print("No structured data extracted.")
    
    print(f"\n7. BATCH SCRAPING RESULTS")
    print("-" * 40)
    
    # Perform batch scraping
    batch_results = scraper.scrape_bank_website(max_pages=5)
    
    summary = batch_results.get('summary', {})
    print(f"✓ Total Pages Scraped: {summary.get('total_pages', 0)}")
    print(f"✓ Successful Scrapes: {summary.get('successful_scrapes', 0)}")
    print(f"✓ Total Content Length: {summary.get('total_content_length', 0)} characters")
    print(f"✓ Unique URLs: {summary.get('unique_urls', 0)}")
    
    print(f"\n8. SEARCH FUNCTIONALITY")
    print("-" * 40)
    
    # Test search functionality
    search_queries = ["bank", "service", "account", "contact"]
    
    for query in search_queries:
        results = scraper.search_scraped_content(query, limit=3)
        print(f"\nSearch for '{query}': {len(results)} results")
        for i, result in enumerate(results[:2], 1):
            print(f"   {i}. {result.get('title', 'No title')}")
            print(f"      URL: {result.get('url', 'N/A')}")
            print(f"      Relevance: {result.get('relevance', 0):.2f}")
            snippet = result.get('snippet', '')
            if snippet:
                preview_snippet = snippet[:150] + "..." if len(snippet) > 150 else snippet
                print(f"      Snippet: {preview_snippet}")
            print()
    
    print(f"\n9. CACHE SUMMARY")
    print("-" * 40)
    cache_summary = scraper.get_cached_content_summary()
    print(f"✓ Total Cached Pages: {cache_summary.get('total_cached_pages', 0)}")
    print(f"✓ Total Content Length: {cache_summary.get('total_content_length', 0)} characters")
    print(f"✓ Cache Hits: {cache_summary.get('cache_hits', 0)}")
    print(f"✓ Configured URLs: {cache_summary.get('configured_urls', 0)}")
    
    last_scrape = cache_summary.get('last_scrape')
    if last_scrape:
        print(f"✓ Last Scrape: {last_scrape}")
    
    print(f"\n10. AVAILABLE INFORMATION SUMMARY")
    print("-" * 40)
    print("After URL scraping, the following information is available:")
    print("📄 Page Content: Full text content from web pages")
    print("🔗 Links: Relevant internal and banking-related links")
    print("📧 Contact Info: Phone numbers and email addresses")
    print("🏷️  Page Titles: Descriptive titles for each page")
    print("⏰ Timestamps: When content was scraped and cached")
    print("🔍 Search: Full-text search across all scraped content")
    print("📊 Metadata: Content hashes, URLs, structured data")
    print("💾 Caching: Intelligent caching to avoid re-scraping")
    print("🎯 Relevance: Scoring system for search results")
    print("📝 Snippets: Contextual content excerpts around search terms")
    
    print(f"\n" + "=" * 60)
    print("Demo completed successfully!")
    print("=" * 60)

if __name__ == "__main__":
    main()
