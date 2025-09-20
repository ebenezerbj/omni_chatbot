#!/usr/bin/env python3
"""
Synchronize NLP service and chatbot service with scraped data
This ensures the chatbot provides up-to-date information from the bank's website
"""

import sys
import os

# Add the project root directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.nlp_service import NLPService
from app.services.chatbot_service import ChatbotService
from app.services.web_scraper_service import WebScraperService
from app.services.website_config_service import WebsiteConfigService
import json

def synchronize_services():
    """Synchronize all services with scraped data"""
    print("=" * 70)
    print("SYNCHRONIZING SERVICES WITH SCRAPED DATA")
    print("=" * 70)
    
    try:
        # Initialize services
        print("\n🔧 Initializing services...")
        nlp_service = NLPService()
        chatbot_service = ChatbotService()
        web_scraper = WebScraperService()
        config_service = WebsiteConfigService()
        
        # Load website configuration
        print("\n📋 Loading website configuration...")
        config_summary = config_service.get_config_summary()
        print(f"   Bank: {config_summary.get('bank_name', 'Unknown')}")
        print(f"   URLs configured: {config_summary.get('total_urls', 0)}")
        
        # Check scraped content status
        print("\n🕸️ Checking scraped content...")
        content_summary = web_scraper.get_cached_content_summary()
        
        if content_summary.get('has_cached_content', False):
            print(f"   ✅ Found cached content: {content_summary.get('pages_count', 0)} pages")
            print(f"   📊 Total characters: {content_summary.get('total_characters', 0):,}")
            print(f"   🕒 Last updated: {content_summary.get('last_updated', 'Unknown')}")
        else:
            print("   ⚠️ No cached content found - running web scraping...")
            
            # Scrape fresh content
            scraping_result = web_scraper.scrape_bank_website(max_pages=10)
            
            if scraping_result.get('success', False):
                print(f"   ✅ Scraped {scraping_result.get('pages_scraped', 0)} pages successfully")
                content_summary = web_scraper.get_cached_content_summary()
            else:
                print(f"   ❌ Scraping failed: {scraping_result.get('message', 'Unknown error')}")
                return
        
        # Synchronize NLP service with scraped content
        print("\n🧠 Synchronizing NLP service...")
        original_patterns = len(nlp_service.intent_patterns.get('account_opening', []))
        
        nlp_service.synchronize_with_scraped_content(web_scraper)
        
        new_patterns = len(nlp_service.intent_patterns.get('account_opening', []))
        print(f"   📈 Account opening patterns: {original_patterns} → {new_patterns}")
        
        # Get content insights
        insights = nlp_service.get_scraped_content_insights(web_scraper)
        if insights.get('status') != 'error':
            print(f"   📊 Account mentions found: {insights.get('account_mentions', 0)}")
            print(f"   🏦 Service mentions found: {insights.get('service_mentions', 0)}")
            print(f"   📝 Unique terms identified: {insights.get('unique_terms', 0)}")
        
        # Test account opening intent detection
        print("\n🧪 Testing enhanced intent detection...")
        test_queries = [
            "what are the requirements to open an account?",
            "how can I create a susu account?",
            "what do I need for a salary account?",
            "account opening requirements"
        ]
        
        correct_detections = 0
        for query in test_queries:
            analysis = nlp_service.analyze_user_message(query, {})
            intent = analysis.get('intent')
            confidence = analysis.get('confidence', 0)
            
            if intent == 'account_opening':
                correct_detections += 1
                status = "✅ DETECTED"
            else:
                status = "❌ MISSED"
            
            print(f"   '{query}' → {intent} ({confidence:.2f}) {status}")
        
        print(f"\n📈 Intent detection accuracy: {correct_detections}/{len(test_queries)} ({correct_detections/len(test_queries)*100:.1f}%)")
        
        # Test chatbot response with synchronized data
        print("\n🤖 Testing chatbot response with synchronized data...")
        
        test_query = "what are the requirements to open an account?"
        print(f"   Query: '{test_query}'")
        
        # Simulate chatbot processing
        analysis = nlp_service.analyze_user_message(test_query, {})
        
        # Test knowledge base search with account opening handler
        kb_result = chatbot_service._handle_account_opening_query(test_query, [])
        
        if kb_result:
            response_length = len(kb_result.get('content', ''))
            confidence = kb_result.get('confidence', 0)
            category = kb_result.get('category', 'unknown')
            
            print(f"   ✅ Generated response: {response_length} characters")
            print(f"   📊 Confidence: {confidence:.2f}")
            print(f"   📁 Category: {category}")
            
            # Show preview of response
            preview = kb_result.get('content', '')[:200] + "..." if len(kb_result.get('content', '')) > 200 else kb_result.get('content', '')
            print(f"   📄 Preview: {preview}")
        else:
            print("   ❌ No response generated")
        
        print("\n" + "=" * 70)
        print("✅ SYNCHRONIZATION COMPLETE")
        print("=" * 70)
        print("The NLP service and chatbot service are now synchronized with")
        print("the latest scraped data from the bank's website. The chatbot")
        print("should now provide accurate, up-to-date account information.")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ Error during synchronization: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    synchronize_services()
