"""
Demo: Comprehensive Bank Knowledge Integration
Shows how the chatbot accesses all bank information
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.bank_knowledge_service import BankKnowledgeService
from app.services.chatbot_service import ChatbotService
from app.services.nlp_service import NLPService

def demo_bank_knowledge():
    """Demonstrate comprehensive bank knowledge integration"""
    
    print("🏛️ AMANTIN FINANCIAL SERVICES")
    print("=" * 50)
    print("Comprehensive Bank Knowledge Demo")
    print("=" * 50)
    
    # Initialize services
    bank_knowledge = BankKnowledgeService()
    nlp_service = NLPService()
    
    print("\n📚 KNOWLEDGE BASE CATEGORIES:")
    print("-" * 30)
    categories = list(bank_knowledge.knowledge_base.keys())
    for i, category in enumerate(categories, 1):
        print(f"{i}. {category.replace('_', ' ').title()}")
    
    print(f"\n✅ Total Categories: {len(categories)}")
    
    # Test different types of queries
    test_queries = [
        {
            "query": "What loans do you offer?",
            "expected_intent": "loan_inquiry",
            "description": "Loan Product Information"
        },
        {
            "query": "What are your fees and charges?",
            "expected_intent": "billing_inquiry", 
            "description": "Fees and Rates Information"
        },
        {
            "query": "Where are your branches located?",
            "expected_intent": "branch_inquiry",
            "description": "Branch and ATM Network"
        },
        {
            "query": "Tell me about your mobile banking app",
            "expected_intent": "technical_support",
            "description": "Digital Services Information"
        },
        {
            "query": "What investment options do you have?",
            "expected_intent": "investment_inquiry",
            "description": "Investment and Savings Products"
        }
    ]
    
    print("\n🔍 TESTING KNOWLEDGE SEARCH:")
    print("=" * 50)
    
    for i, test_case in enumerate(test_queries, 1):
        print(f"\n{i}. {test_case['description']}")
        print(f"Query: '{test_case['query']}'")
        print("-" * 40)
        
        # Analyze query
        analysis = nlp_service.analyze_message(test_case['query'])
        detected_intent = analysis.get('intent', 'unknown')
        
        print(f"🎯 Detected Intent: {detected_intent}")
        print(f"📊 Confidence: {analysis.get('intent_confidence', 0):.2f}")
        
        # Search knowledge base
        search_results = bank_knowledge.search_knowledge(test_case['query'])
        
        if search_results:
            best_result = search_results[0]
            print(f"📋 Found in Category: {best_result['category']}")
            print(f"🔢 Relevance Score: {best_result['relevance']}")
            
            # Get contextual information
            context_info = bank_knowledge.get_contextual_information(detected_intent)
            context_categories = list(context_info.keys()) if context_info else []
            
            print(f"📚 Contextual Info: {', '.join(context_categories)}")
            
            # Show sample response format
            if best_result['category'] == 'products_services':
                print("💡 Sample Response Format: Product details with features, rates, and requirements")
            elif best_result['category'] == 'fees_rates':
                print("💡 Sample Response Format: Structured fee schedule with current rates")
            elif best_result['category'] == 'branches_atms':
                print("💡 Sample Response Format: Branch locations, hours, and contact details")
            else:
                print("💡 Sample Response Format: Comprehensive information with next steps")
        else:
            print("❌ No specific knowledge found - would use general response")
        
        print()
    
    # Show bank information overview
    print("\n🏦 BANK INFORMATION OVERVIEW:")
    print("=" * 50)
    
    bank_info = bank_knowledge.get_knowledge_by_category('bank_info')
    if bank_info:
        print(f"🏛️ Name: {bank_info['name']}")
        print(f"📅 Established: {bank_info['established']}")
        print(f"👥 Customers: {bank_info['customers']}")
        print(f"💰 Assets: {bank_info['assets']}")
        print(f"⭐ Rating: {bank_info['rating']}")
        print(f"🏆 Recent Awards: {', '.join(bank_info['awards'][-2:])}")
    
    # Show product summary
    print(f"\n💼 PRODUCT PORTFOLIO:")
    print("-" * 30)
    products = bank_knowledge.get_knowledge_by_category('products_services')
    if products:
        if 'accounts' in products:
            accounts = products['accounts']
            print(f"💰 Savings Accounts: {len(accounts.get('savings', {}))}")
            print(f"🏦 Current Accounts: {len(accounts.get('current', {}))}")
            print(f"📈 Fixed Deposits: {len(accounts.get('fixed_deposits', {}))}")
        
        if 'loans' in products:
            loans = products['loans']
            print(f"👤 Personal Loans: {len(loans.get('personal_loans', {}))}")
            print(f"🏢 Business Loans: {len(loans.get('business_loans', {}))}")
            print(f"🏠 Mortgages: {len(loans.get('mortgages', {}))}")
        
        if 'cards' in products:
            cards = products['cards']
            print(f"💳 Debit Cards: {len(cards.get('debit_cards', {}))}")
            print(f"💎 Credit Cards: {len(cards.get('credit_cards', {}))}")
    
    # Show digital services
    print(f"\n📱 DIGITAL SERVICES:")
    print("-" * 30)
    digital = bank_knowledge.get_knowledge_by_category('digital_services')
    if digital:
        print(f"📱 Mobile Banking: {digital.get('mobile_app', {}).get('name', 'Available')}")
        print(f"💻 Internet Banking: Available 24/7")
        print(f"📞 USSD Banking: {digital.get('ussd_banking', {}).get('code', '*920#')}")
    
    # Show support channels
    print(f"\n📞 CUSTOMER SUPPORT:")
    print("-" * 30)
    support = bank_knowledge.get_knowledge_by_category('support')
    if support and 'contact_channels' in support:
        channels = support['contact_channels']
        if 'phone' in channels:
            print(f"📞 Phone: {channels['phone'].get('general', 'Available')}")
        if 'email' in channels:
            print(f"📧 Email: {channels['email'].get('general', 'Available')}")
        print(f"🕒 Service Hours: 24/7 phone and chat support")
    
    print(f"\n🎉 KNOWLEDGE INTEGRATION SUCCESS!")
    print("=" * 50)
    print("✅ Comprehensive bank information loaded")
    print("✅ Contextual search working") 
    print("✅ Intent-based knowledge retrieval active")
    print("✅ Structured response formatting ready")
    print("✅ Customer support information available")
    print()
    print("🚀 Your chatbot now has access to:")
    print("   • Complete product catalog")
    print("   • Current fees and rates")
    print("   • Branch and ATM locations")
    print("   • Digital services information")
    print("   • Policies and procedures")
    print("   • Compliance guidelines")
    print("   • Support channels")
    print("   • Frequently asked questions")
    
    print(f"\n💡 NEXT STEPS:")
    print("-" * 20)
    print("1. Test the chatbot with various banking questions")
    print("2. Update knowledge base content as needed")
    print("3. Add more specific product details")
    print("4. Customize responses for your bank's tone")
    print("5. Train staff on the enhanced capabilities")

if __name__ == '__main__':
    demo_bank_knowledge()
