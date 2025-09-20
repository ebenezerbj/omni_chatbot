"""
Direct Account Creation Information from Scraped Data
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.web_scraper_service import WebScraperService
from app.services.website_config_service import WebsiteConfigService
from app.services.bank_knowledge_service import BankKnowledgeService

def get_account_creation_info():
    """Get account creation information directly from data sources"""
    
    print("=" * 70)
    print("HOW TO CREATE AN ACCOUNT - AMANTIN & KASEI COMMUNITY BANK")
    print("=" * 70)
    
    # Initialize services
    scraper = WebScraperService()
    config_service = WebsiteConfigService()
    knowledge_service = BankKnowledgeService()
    
    # Load and scrape website data
    enabled_urls = config_service.get_enabled_urls()
    scraper.add_bank_urls(enabled_urls)
    scraping_data = scraper.scrape_bank_website(max_pages=5)
    
    print("\n🏦 ACCOUNT CREATION INFORMATION FROM LIVE WEBSITE:")
    print("-" * 50)
    
    # Search for account creation information
    account_queries = ["create account", "account", "open account", "new account"]
    
    all_account_info = []
    for query in account_queries:
        results = scraper.search_scraped_content(query, limit=2)
        all_account_info.extend(results)
    
    # Remove duplicates and display
    seen_urls = set()
    unique_results = []
    for result in all_account_info:
        if result['url'] not in seen_urls:
            unique_results.append(result)
            seen_urls.add(result['url'])
    
    for result in unique_results[:3]:  # Top 3 results
        print(f"\n📄 {result.get('title', 'N/A')}")
        print(f"🔗 URL: {result.get('url', 'N/A')}")
        print(f"🎯 Relevance: {result.get('relevance', 0):.2f}")
        snippet = result.get('snippet', '')
        if snippet:
            print(f"📝 Information: {snippet}")
        print("-" * 50)
    
    print("\n🎯 KNOWLEDGE BASE - ACCOUNT INFORMATION:")
    print("-" * 50)
    
    # Get account information from knowledge base
    kb_account_info = knowledge_service.search_knowledge("account")
    
    # Debug: Check the structure of kb_account_info
    print(f"Knowledge base data type: {type(kb_account_info)}")
    print(f"Knowledge base data: {kb_account_info}")
    
    if isinstance(kb_account_info, dict):
        for category, info in kb_account_info.items():
            if info and len(str(info).strip()) > 10:  # Only show non-empty info
                print(f"\n📚 {category.replace('_', ' ').title()}:")
                print(f"   {info}")
    elif isinstance(kb_account_info, list):
        for i, item in enumerate(kb_account_info):
            print(f"\n📚 Knowledge Item {i+1}:")
            print(f"   {item}")
    else:
        print(f"\n📚 Account Information:")
        print(f"   {kb_account_info}")
    
    print("\n" + "=" * 70)
    print("COMPLETE ACCOUNT CREATION GUIDE")
    print("=" * 70)
    
    print("\n💼 AVAILABLE ACCOUNT TYPES:")
    print("   🏦 Susu Account")
    print("      • Purpose: Daily/weekly savings deposits")
    print("      • Features: Mobile banker assigned")
    print("      • Best for: Regular savers")
    print()
    print("   💰 Salary Account") 
    print("      • Purpose: Salary deposits and management")
    print("      • Features: Easy salary processing")
    print("      • Best for: Employed individuals")
    
    print("\n📋 STEP-BY-STEP ACCOUNT CREATION:")
    print("   1️⃣  Visit Website: https://amankacombank.com")
    print("   2️⃣  Look for: 'Create an account' button")
    print("   3️⃣  Select: Account type (Susu or Salary)")
    print("   4️⃣  Fill: Application form with personal details")
    print("   5️⃣  Submit: Required documents")
    print("   6️⃣  Wait: for bank approval and mobile banker assignment")
    print("   7️⃣  Start: Easy banking transactions")
    
    print("\n🔧 BANKING SERVICES AVAILABLE:")
    print("   ✅ Smart Banking - Banking at your comfort time")
    print("   ✅ Secure Money Transfer - Safe money transfers")
    print("   ✅ Mobile Banking - Mobile banker assistance")
    print("   ✅ Save with Us - Safe money keeping")
    
    print("\n📞 CONTACT INFORMATION:")
    print("   🌐 Website: https://amankacombank.com")
    print("   📧 For questions: Visit products page for details")
    print("   🏢 Visit: Bank branch for in-person assistance")
    
    print("\n💡 ADDITIONAL FEATURES:")
    print("   • Tailor-made services for your financial needs")
    print("   • Best solutions to financial problems") 
    print("   • Sustainable banking practices")
    print("   • Community-focused banking approach")
    
    print("\n🎉 BANK PERFORMANCE (2023):")
    print("   📈 75% profit growth - showing bank stability")
    print("   🏆 Impressive growth record")
    print("   💪 Strong financial position")
    
    print("\n" + "=" * 70)
    print("READY TO START YOUR BANKING JOURNEY!")
    print("Visit https://amankacombank.com and click 'Create an account'")
    print("=" * 70)

if __name__ == "__main__":
    get_account_creation_info()
