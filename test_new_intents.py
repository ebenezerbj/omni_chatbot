#!/usr/bin/env python3
"""
Test Script for New Intent Integration
Tests all priority intents with sample queries
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.nlp_service import NLPService
from app.services.chatbot_service import ChatbotService

def test_priority_intents():
    """Test all priority intents with sample queries"""
    print("=" * 70)
    print("TESTING PRIORITY INTENT INTEGRATION")
    print("=" * 70)
    
    # Initialize services
    nlp_service = NLPService()
    chatbot_service = ChatbotService()
    
    # Test queries for each intent
    test_queries = {
        'loan_inquiry': ['I need information about loans', 'What personal loans do you offer?', 'How can I apply for a business loan?', 'What are your mortgage rates?'],
        'account_inquiry': ['What types of accounts do you have?', 'Tell me about savings accounts', 'I want to open a current account', 'What are the account fees?'],
        'card_inquiry': ['What credit cards do you offer?', 'I need a debit card', 'How do I apply for a card?', 'What are the card benefits?'],
        'digital_banking_inquiry': ['How does mobile banking work?', 'Can I bank online?', 'What is the USSD code?', 'Tell me about your banking app'],
        'branch_atm_inquiry': ['Where is the nearest branch?', 'Find ATM locations', 'What are your branch hours?', 'I need contact information'],
        'fees_rates_inquiry': ['What are your fees?', 'Show me interest rates', 'How much does it cost?', 'What are the charges?'],
        'support_complaint': ['I need help with my account', 'I want to make a complaint', 'Can I speak to customer service?', 'I have a problem'],
        'security_fraud': ['Is my account secure?', 'I suspect fraud on my account', 'How do I change my password?', 'Report suspicious activity'],
        'bank_information': ['Tell me about your bank', 'What are your contact details?', 'When was the bank established?', 'Where is your head office?'],
        'promotions_offers': ['What promotions do you have?', 'Are there any special offers?', 'Do you have discounts?', 'What deals are available?'],
    }
    
    print(f"\n🧪 Testing {len(test_queries)} intents with sample queries:")
    
    total_tests = 0
    passed_tests = 0
    
    for intent_name, queries in test_queries.items():
        print(f"\n📋 Testing {intent_name}:")
        print("-" * 40)
        
        for i, query in enumerate(queries, 1):
            total_tests += 1
            
            # Test intent recognition
            try:
                result = nlp_service.process_query(query)
                detected_intent = result.get('intent', 'unknown')
                confidence = result.get('confidence', 0.0)
                
                if detected_intent == intent_name:
                    print(f"  ✅ Query {i}: '{query}'")
                    print(f"     Intent: {detected_intent} (confidence: {confidence:.2f})")
                    passed_tests += 1
                else:
                    print(f"  ❌ Query {i}: '{query}'")
                    print(f"     Expected: {intent_name}, Got: {detected_intent} ({confidence:.2f})")
                
                # Test chatbot response (if handler exists)
                try:
                    response = chatbot_service.process_query(query)
                    if response and response.get('content'):
                        response_preview = response['content'][:100] + "..."
                        print(f"     Response: {response_preview}")
                except Exception as e:
                    print(f"     ⚠️ Handler not integrated yet: {e}")
                
            except Exception as e:
                print(f"  ❌ Error testing '{query}': {e}")
    
    print(f"\n" + "=" * 70)
    print(f"📊 TEST RESULTS:")
    print(f"   Total Tests: {total_tests}")
    print(f"   Passed: {passed_tests}")
    print(f"   Failed: {total_tests - passed_tests}")
    print(f"   Success Rate: {(passed_tests/total_tests)*100:.1f}%")
    print("=" * 70)

if __name__ == "__main__":
    test_priority_intents()
