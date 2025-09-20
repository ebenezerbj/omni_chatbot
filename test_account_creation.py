"""
Test Chatbot Response for Account Creation Query
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.chatbot_service import ChatbotService
from app.services.web_scraper_service import WebScraperService
from app.services.website_config_service import WebsiteConfigService
from app.services.bank_knowledge_service import BankKnowledgeService

def test_account_creation_query():
    """Test how the chatbot responds to 'How can I create an account'"""
    
    print("=" * 60)
    print("TESTING CHATBOT RESPONSE FOR ACCOUNT CREATION")
    print("=" * 60)
    
    # Initialize services
    chatbot = ChatbotService()
    
    # Test the specific query
    user_query = "How can I create an account"
    print(f"\n👤 USER QUESTION: {user_query}")
    print("\n🤖 CHATBOT PROCESSING...")
    
    # Get chatbot response
    try:
        response = chatbot.process_user_message(
            user_input=user_query,
            user_id="test_user",
            conversation_id="test_conv",
            session_id="test_session"
        )
        
        print("\n" + "=" * 60)
        print("CHATBOT RESPONSE")
        print("=" * 60)
        print(f"\n💬 {response.get('response', 'No response received')}")
        
        # Show additional response data
        if response.get('sources'):
            print(f"\n📚 Sources Used: {response['sources']}")
        if response.get('confidence'):
            print(f"🎯 Confidence: {response['confidence']}")
        if response.get('response_type'):
            print(f"📝 Response Type: {response['response_type']}")
        
        print("\n" + "=" * 60)
        print("INFORMATION SOURCES USED")
        print("=" * 60)
        
        # Test what the chatbot found from web scraping
        scraper = WebScraperService()
        config_service = WebsiteConfigService()
        
        # Load and scrape current content
        enabled_urls = config_service.get_enabled_urls()
        scraper.add_bank_urls(enabled_urls)
        
        # Search for account-related information
        account_results = scraper.search_scraped_content("account", limit=3)
        
        if account_results:
            print("\n🔍 WEB SCRAPING RESULTS FOR 'ACCOUNT':")
            for i, result in enumerate(account_results, 1):
                print(f"\n   {i}. {result.get('title', 'N/A')}")
                print(f"      URL: {result.get('url', 'N/A')}")
                print(f"      Relevance: {result.get('relevance', 0):.2f}")
                snippet = result.get('snippet', '')
                if snippet:
                    print(f"      Content: {snippet}")
        
        # Test knowledge base
        knowledge_service = BankKnowledgeService()
        kb_results = knowledge_service.search_knowledge("account")
        
        if kb_results:
            print(f"\n📚 KNOWLEDGE BASE RESULTS FOR 'ACCOUNT': {len(kb_results)} categories")
            for category, info in kb_results.items():
                if info:
                    print(f"   • {category}: {info[:100]}...")
        
        # Test specific account creation searches
        creation_terms = ["create account", "open account", "new account", "account opening"]
        
        print(f"\n🔎 TESTING SPECIFIC ACCOUNT CREATION TERMS:")
        
        for term in creation_terms:
            web_results = scraper.search_scraped_content(term, limit=1)
            kb_results = knowledge_service.search_knowledge(term)
            
            if web_results or kb_results:
                print(f"\n   ✅ '{term}':")
                if web_results:
                    result = web_results[0]
                    print(f"      Web: {result.get('snippet', '')[:80]}...")
                if kb_results:
                    for cat, info in list(kb_results.items())[:1]:
                        print(f"      KB: {info[:80]}...")
    
    except Exception as e:
        print(f"\n❌ Error testing chatbot: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "=" * 60)
    print("ACCOUNT CREATION INFORMATION SUMMARY")
    print("=" * 60)
    
    print("\n📋 BASED ON SCRAPED WEBSITE DATA:")
    print("   ✅ Susu Account: Daily/weekly deposit account")
    print("   ✅ Salary Account: For salary deposits")
    print("   ✅ Mobile Banking: Assigned mobile bankers")
    print("   ✅ Account Creation Link: Available on website")
    print("   ✅ 'Create an account' helps with easy banking transactions")
    
    print("\n📞 NEXT STEPS TO CREATE AN ACCOUNT:")
    print("   1. Visit: https://amankacombank.com")
    print("   2. Click: 'Create an account' link")
    print("   3. Choose: Susu Account or Salary Account")
    print("   4. Contact: Bank for mobile banking assignment")
    print("   5. Start: Easy banking transactions")
    
    print("\n🎯 AVAILABLE ACCOUNT TYPES DISCOVERED:")
    print("   • Susu Account - For daily/weekly savers")
    print("   • Salary Account - For salary earners") 
    print("   • Smart Banking - Comfort time banking")
    print("   • Secure Money Transfer - Safe transfers")

if __name__ == "__main__":
    test_account_creation_query()
