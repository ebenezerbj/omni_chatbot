#!/usr/bin/env python3
"""
Website Integration Demo
Demonstrates how the chatbot can read from bank website to answer questions
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.chatbot_service import ChatbotService
from app.services.website_config_service import WebsiteConfigService, EXAMPLE_BANK_URLS

def demo_website_integration():
    """Demonstrate website integration capabilities"""
    print("🌐 BANK WEBSITE INTEGRATION DEMO")
    print("=" * 60)
    print("This demo shows how your chatbot can read from your bank website")
    print("to provide real-time, up-to-date answers to customer questions.\n")
    
    # Initialize services
    chatbot = ChatbotService()
    website_config = WebsiteConfigService()
    
    # Show current configuration
    config_summary = website_config.get_config_summary()
    print(f"📊 CURRENT CONFIGURATION:")
    print(f"   Total URLs: {config_summary['total_urls']}")
    print(f"   Enabled URLs: {config_summary['enabled_urls']}")
    print(f"   Scraping Enabled: {config_summary['scraping_enabled']}")
    print()
    
    # If no URLs configured, add examples
    if config_summary['total_urls'] == 0:
        print("🔧 SETTING UP EXAMPLE URLS...")
        print("Adding example bank website URLs for demonstration:\n")
        
        for example in EXAMPLE_BANK_URLS[:3]:  # Add first 3 examples
            success = website_config.add_url(example['url'], example['description'])
            if success:
                print(f"   ✅ Added: {example['url']} - {example['description']}")
            else:
                print(f"   ❌ Failed to add: {example['url']}")
        print()
    
    # Configure chatbot with URLs
    enabled_urls = website_config.get_enabled_urls()
    chatbot.configure_website_urls(enabled_urls)
    
    print(f"🔗 CONFIGURED URLS:")
    for url in enabled_urls:
        print(f"   • {url}")
    print()
    
    # Demonstrate scraping (simulation)
    print("🤖 CHATBOT INTEGRATION DEMO")
    print("-" * 40)
    
    demo_questions = [
        "What types of loans do you offer?",
        "Tell me about your savings accounts",
        "What are your current interest rates?",
        "Where are your branch locations?",
        "How do I apply for a credit card?"
    ]
    
    print("Here's how your chatbot will work with website integration:\n")
    
    for i, question in enumerate(demo_questions, 1):
        print(f"{i}. Customer asks: '{question}'")
        print("   🔍 Chatbot searches:")
        print("      • Static knowledge base (your existing data)")
        print("      • Live website content (real-time information)")
        print("      • Combines both sources for comprehensive answer")
        print("   ✨ Result: Complete, up-to-date response with source references")
        print()
    
    print("🎯 BENEFITS OF WEBSITE INTEGRATION:")
    print("-" * 40)
    benefits = [
        "Always current information (rates, products, policies)",
        "Reduces manual knowledge base updates", 
        "Sources answers from your official website",
        "Provides links to relevant web pages",
        "Handles new products/services automatically",
        "Combines institutional knowledge with live data"
    ]
    
    for benefit in benefits:
        print(f"✅ {benefit}")
    
    print("\n" + "=" * 60)
    print("🚀 TO ENABLE WEBSITE INTEGRATION:")
    print("1. Access admin panel: http://localhost:5000/admin/website-management")
    print("2. Add your bank website URLs")
    print("3. Click 'Scrape Website Now'")
    print("4. Your chatbot will now use live website content!")
    print("\n💡 The chatbot will automatically combine:")
    print("   • Your static knowledge base (comprehensive bank info)")
    print("   • Live website content (current rates, products, news)")
    print("   • Contextual responses based on customer intent")
    
    return True

if __name__ == "__main__":
    try:
        demo_website_integration()
        print("\n✨ Demo completed successfully!")
        print("Your chatbot is ready for website integration!")
    except Exception as e:
        print(f"\n❌ Demo error: {e}")
        print("Please check your setup and try again.")
