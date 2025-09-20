#!/usr/bin/env python3
"""
Practical Intent Integration for Amantin Financial Services
Integrates high-priority intents and handlers into existing services
"""

import sys
import os

# Add the project root directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.bank_knowledge_service import BankKnowledgeService
from app.services.nlp_service import NLPService
from app.services.chatbot_service import ChatbotService

def integrate_priority_intents():
    """Integrate priority intents into the existing services"""
    print("=" * 80)
    print("PRACTICAL INTENT INTEGRATION - AMANTIN FINANCIAL SERVICES")
    print("Adding high-priority banking intents to existing chatbot")
    print("=" * 80)
    
    # Define priority intents with proper patterns
    priority_intents = {
        'loan_inquiry': {
            'patterns': [
                r'\b(loan|loans)\s*(information|info|details|help)\b',
                r'\b(personal|business|home|mortgage|car)\s*(loan|loans)\b',
                r'\b(apply|applying)\s*(for\s*)?(loan|loans)\b',
                r'\b(borrow|borrowing)\s*(money|cash|funds)\b',
                r'\b(loan|loans)\s*(rate|rates|interest|amount|eligibility)\b'
            ],
            'keywords': ['loan', 'borrow', 'personal loan', 'business loan', 'mortgage', 'interest rate'],
            'category': 'loans'
        },
        
        'account_inquiry': {
            'patterns': [
                r'\b(account|accounts)\s*(type|types|kind|option|information)\b',
                r'\b(savings|current|checking|fixed|deposit)\s*(account|accounts)\b',
                r'\b(account|accounts)\s*(feature|features|benefit|benefits)\b',
                r'\b(minimum|balance|requirement|requirements)\b',
                r'\b(account|accounts)\s*(fee|fees|charge|charges)\b'
            ],
            'keywords': ['account', 'savings', 'current', 'fixed deposit', 'minimum balance', 'account fees'],
            'category': 'accounts'
        },
        
        'card_inquiry': {
            'patterns': [
                r'\b(card|cards)\s*(type|types|kind|information|details)\b',
                r'\b(debit|credit)\s*(card|cards)\b',
                r'\b(card|cards)\s*(application|apply|applying)\b',
                r'\b(card|cards)\s*(benefit|benefits|feature|features)\b',
                r'\b(visa|mastercard|atm)\s*(card|cards)\b'
            ],
            'keywords': ['card', 'debit card', 'credit card', 'visa', 'mastercard', 'card benefits'],
            'category': 'cards'
        },
        
        'digital_banking_inquiry': {
            'patterns': [
                r'\b(mobile|online|internet|digital)\s*(banking|bank)\b',
                r'\b(mobile|banking)\s*(app|application)\b',
                r'\b(online\s*)?(transfer|payment|bill)\b',
                r'\b(ussd|sms)\s*(banking|bank|code)\b',
                r'\b(digital\s*)?(service|services)\b'
            ],
            'keywords': ['mobile banking', 'online banking', 'banking app', 'digital services', 'ussd'],
            'category': 'digital_services'
        },
        
        'branch_atm_inquiry': {
            'patterns': [
                r'\b(branch|branches)\s*(location|address|near|nearest)\b',
                r'\b(atm|atms)\s*(location|near|nearest)\b',
                r'\b(find|locate|where)\s*(branch|atm|office)\b',
                r'\b(branch|branches)\s*(hour|hours|time|timing)\b',
                r'\b(contact|phone|address)\s*(information|details)\b'
            ],
            'keywords': ['branch', 'atm', 'location', 'address', 'branch hours', 'contact'],
            'category': 'branches_atms'
        },
        
        'fees_rates_inquiry': {
            'patterns': [
                r'\b(fee|fees|charge|charges)\s*(information|details|list)\b',
                r'\b(interest|rate|rates)\s*(information|current|latest)\b',
                r'\b(how\s*much|cost|price|pricing)\b',
                r'\b(account|transaction|service)\s*(fee|fees|charge|charges)\b',
                r'\b(deposit|loan|savings)\s*(rate|rates|interest)\b'
            ],
            'keywords': ['fees', 'charges', 'interest rates', 'pricing', 'cost'],
            'category': 'fees_rates'
        },
        
        'support_complaint': {
            'patterns': [
                r'\b(help|support|assistance)\s*(me|with|customer|service)?\b',
                r'\b(complain|complaint|complains|problem|issue)\b',
                r'\b(customer\s*)?(support|service|care)\b',
                r'\b(speak|talk)\s*(to|with)\s*(someone|agent|manager)\b',
                r'\b(resolve|fix|solve)\s*(issue|problem)\b'
            ],
            'keywords': ['help', 'support', 'complaint', 'customer service', 'problem', 'assistance'],
            'category': 'support'
        },
        
        'security_fraud': {
            'patterns': [
                r'\b(security|secure|safety|protection)\b',
                r'\b(fraud|scam|phishing|suspicious)\b',
                r'\b(password|pin|authentication)\s*(reset|change|help)\b',
                r'\b(account\s*)?(security|safety|protection)\b',
                r'\b(report|suspect)\s*(fraud|scam|suspicious)\b'
            ],
            'keywords': ['security', 'fraud', 'scam', 'password', 'authentication', 'protection'],
            'category': 'security'
        },
        
        'bank_information': {
            'patterns': [
                r'\b(about|information)\s*(bank|amantin|company)\b',
                r'\b(bank\s*)?(history|background|establishment)\b',
                r'\b(contact|address|location)\s*(information|details)\b',
                r'\b(working|business)\s*(hour|hours|time)\b',
                r'\b(bank\s*)?(license|registration|certification)\b'
            ],
            'keywords': ['about bank', 'bank information', 'company', 'contact', 'business hours'],
            'category': 'bank_info'
        },
        
        'promotions_offers': {
            'patterns': [
                r'\b(promotion|promotions|offer|offers)\b',
                r'\b(special|current|latest)\s*(deal|deals|offer|offers)\b',
                r'\b(discount|bonus|reward|rewards)\b',
                r'\b(campaign|promo|special)\b',
                r'\b(new\s*)?(customer|account)\s*(bonus|offer)\b'
            ],
            'keywords': ['promotions', 'offers', 'deals', 'discount', 'bonus', 'rewards'],
            'category': 'promotions'
        }
    }
    
    print(f"\\n🎯 Integrating {len(priority_intents)} priority intents:")
    for intent_name in priority_intents.keys():
        print(f"  ✅ {intent_name}")
    
    # Generate integration code
    generate_nlp_integration(priority_intents)
    generate_chatbot_integration(priority_intents)
    generate_test_script(priority_intents)
    
    print(f"\\n📁 Generated integration files:")
    print("  📄 nlp_intent_integration.py - Add patterns to NLP service")
    print("  📄 chatbot_handler_integration.py - Add handlers to ChatBot service")  
    print("  📄 test_new_intents.py - Test the new intents")
    
    print(f"\\n" + "=" * 80)
    print("✅ INTEGRATION READY - Use generated files to enhance your chatbot")
    print("=" * 80)

def generate_nlp_integration(intents):
    """Generate NLP service integration code"""
    
    content = '''#!/usr/bin/env python3
"""
NLP Service Intent Integration
Add these patterns to your NLP service
"""

# Add these patterns to NLPService.intent_patterns dictionary
PRIORITY_INTENT_PATTERNS = {
'''
    
    for intent_name, intent_data in intents.items():
        content += f"    '{intent_name}': [\n"
        for pattern in intent_data['patterns']:
            content += f"        r'{pattern}',\n"
        content += "    ],\n"
    
    content += '''
}

def integrate_patterns_to_nlp_service():
    """
    Integration instructions for NLPService:
    
    1. Open app/services/nlp_service.py
    2. Find the __init__ method and self.intent_patterns
    3. Add the patterns from PRIORITY_INTENT_PATTERNS
    
    Example:
    self.intent_patterns.update(PRIORITY_INTENT_PATTERNS)
    """
    pass

if __name__ == "__main__":
    print("Priority Intent Patterns Generated")
    print(f"Patterns for {len(PRIORITY_INTENT_PATTERNS)} intents")
    print("Ready for integration into NLP service")
'''
    
    with open('nlp_intent_integration.py', 'w', encoding='utf-8') as f:
        f.write(content)

def generate_chatbot_integration(intents):
    """Generate ChatBot service integration code"""
    
    content = '''#!/usr/bin/env python3
"""
ChatBot Service Handler Integration
Add these handlers to your ChatBot service
"""

from typing import Dict, List, Optional
from flask import current_app

class ChatbotHandlerIntegration:
    """Handler methods for new intents - integrate into ChatbotService class"""
    
'''
    
    for intent_name, intent_data in intents.items():
        method_name = f"_handle_{intent_name}"
        category = intent_data['category']
        keywords = "', '".join(intent_data['keywords'][:3])  # First 3 keywords
        
        content += f'''
    def {method_name}(self, query: str, entities: List) -> Optional[Dict]:
        """Handle {intent_name} queries with bank knowledge and web data integration"""
        try:
            response_parts = []
            confidence = 0.88
            
            # Search knowledge base for {category} information
            kb_results = self.bank_knowledge.search_knowledge("{category}")
            
            if kb_results:
                # Get the most relevant result
                best_match = kb_results[0]
                content = best_match.get('content', {{}})
                
                if isinstance(content, dict) and content:
                    # Format response based on intent type
                    response_parts.append("📋 **{intent_name.replace('_', ' ').title()} Information:**")
                    
                    # Extract relevant information
                    if '{category}' in content:
                        category_data = content['{category}']
                        if isinstance(category_data, dict):
                            # Process category-specific data
                            for key, value in list(category_data.items())[:3]:  # Top 3 items
                                if isinstance(value, dict):
                                    name = value.get('name', key.replace('_', ' ').title())
                                    response_parts.append(f"• **{{name}}**")
                                    
                                    # Add key details
                                    for detail_key, detail_value in list(value.items())[:2]:
                                        if detail_key != 'name' and isinstance(detail_value, (str, int, float)):
                                            response_parts.append(f"  - {{detail_key.replace('_', ' ').title()}}: {{detail_value}}")
                        else:
                            response_parts.append(f"• {{str(category_data)[:200]}}")
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("{keywords}", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("\\n🌐 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:120] + "..." if len(result['snippet']) > 120 else result['snippet']
                    response_parts.append(f"• {{snippet}}")
            
            # Fallback response if no specific data found
            if not response_parts:
                response_parts.append(self._get_fallback_response("{intent_name}"))
            
            # Add contact information
            response_parts.append("\\n📞 **Need more help?** Call 0302-123-456 or visit any branch!")
            
            final_response = "\\n".join(response_parts)
            
            return {{
                'content': final_response,
                'confidence': confidence,
                'category': 'integrated_{intent_name}',
                'suggestions': self._get_intent_suggestions(intent_name)
            }}
            
        except Exception as e:
            current_app.logger.error(f"Error handling {intent_name}: {{e}}")
            return None
'''
    
    content += '''
    
    def _get_fallback_response(self, intent_name: str) -> str:
        """Get fallback response for intent"""
        fallback_responses = {
            'loan_inquiry': "We offer various loan products including personal loans, business loans, and mortgages with competitive rates and flexible terms.",
            'account_inquiry': "We provide savings accounts, current accounts, and fixed deposits with attractive features and benefits.",
            'card_inquiry': "We offer debit and credit cards with great benefits, security features, and convenient payment options.",
            'digital_banking_inquiry': "Our digital banking services include mobile banking app, online banking, and USSD services for 24/7 convenience.",
            'branch_atm_inquiry': "We have convenient branch locations and ATMs across Ghana to serve you better.",
            'fees_rates_inquiry': "We maintain competitive and transparent pricing for all our banking services and products.",
            'support_complaint': "Our customer support team is ready to assist you with any questions or concerns you may have.",
            'security_fraud': "We take security seriously and have robust measures to protect your account and personal information.",
            'bank_information': "Amantin Financial Services is a leading digital-first bank committed to providing innovative financial solutions.",
            'promotions_offers': "We regularly offer special promotions and deals for our valued customers. Check our latest offers!"
        }
        
        return fallback_responses.get(intent_name, f"I can help you with {intent_name.replace('_', ' ')}. What specific information would you like?")
    
    def _get_intent_suggestions(self, intent_name: str) -> List[str]:
        """Get follow-up suggestions for intent"""
        suggestions_map = {
            'loan_inquiry': ["What are loan requirements?", "Show me interest rates", "How to apply for loan?"],
            'account_inquiry': ["What accounts do you offer?", "Show me account features", "How to open account?"],
            'card_inquiry': ["What cards are available?", "Show me card benefits", "How to apply for card?"],
            'digital_banking_inquiry': ["How to use mobile app?", "What online services?", "Is it secure?"],
            'branch_atm_inquiry': ["Find nearest branch", "Branch working hours", "Contact information"],
            'fees_rates_inquiry': ["Show me all fees", "Current interest rates", "How to avoid charges?"],
            'support_complaint': ["File a complaint", "Speak to manager", "Get help with issue"],
            'security_fraud': ["Report suspicious activity", "Change password", "Account security tips"],
            'bank_information': ["About our bank", "Contact details", "Our services"],
            'promotions_offers': ["Current offers", "Special deals", "How to qualify?"]
        }
        
        return suggestions_map.get(intent_name, ["Tell me more", "Contact support", "Find branch"])

def integration_instructions():
    """
    Integration instructions for ChatbotService:
    
    1. Open app/services/chatbot_service.py
    2. Add all the handler methods from ChatbotHandlerIntegration class
    3. Update the _search_knowledge_base method to call appropriate handlers
    4. Test the integration thoroughly
    
    Example integration in _search_knowledge_base:
    
    # Add intent-specific handling
    if intent == 'loan_inquiry':
        return self._handle_loan_inquiry(query, entities)
    elif intent == 'account_inquiry':
        return self._handle_account_inquiry(query, entities)
    # ... add other intents
    """
    pass

if __name__ == "__main__":
    print("Priority Intent Handlers Generated")
    print("Ready for integration into ChatBot service")
'''
    
    with open('chatbot_handler_integration.py', 'w', encoding='utf-8') as f:
        f.write(content)

def generate_test_script(intents):
    """Generate test script for new intents"""
    
    content = '''#!/usr/bin/env python3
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
'''
    
    for intent_name, intent_data in intents.items():
        # Generate sample test queries
        test_samples = generate_test_queries(intent_name, intent_data['keywords'])
        content += f"        '{intent_name}': {test_samples},\n"
    
    content += '''    }
    
    print(f"\\n🧪 Testing {len(test_queries)} intents with sample queries:")
    
    total_tests = 0
    passed_tests = 0
    
    for intent_name, queries in test_queries.items():
        print(f"\\n📋 Testing {intent_name}:")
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
    
    print(f"\\n" + "=" * 70)
    print(f"📊 TEST RESULTS:")
    print(f"   Total Tests: {total_tests}")
    print(f"   Passed: {passed_tests}")
    print(f"   Failed: {total_tests - passed_tests}")
    print(f"   Success Rate: {(passed_tests/total_tests)*100:.1f}%")
    print("=" * 70)

if __name__ == "__main__":
    test_priority_intents()
'''
    
    with open('test_new_intents.py', 'w', encoding='utf-8') as f:
        f.write(content)

def generate_test_queries(intent_name, keywords):
    """Generate sample test queries for an intent"""
    
    query_templates = {
        'loan_inquiry': [
            "I need information about loans",
            "What personal loans do you offer?",
            "How can I apply for a business loan?",
            "What are your mortgage rates?"
        ],
        'account_inquiry': [
            "What types of accounts do you have?",
            "Tell me about savings accounts",
            "I want to open a current account",
            "What are the account fees?"
        ],
        'card_inquiry': [
            "What credit cards do you offer?",
            "I need a debit card",
            "How do I apply for a card?",
            "What are the card benefits?"
        ],
        'digital_banking_inquiry': [
            "How does mobile banking work?",
            "Can I bank online?",
            "What is the USSD code?",
            "Tell me about your banking app"
        ],
        'branch_atm_inquiry': [
            "Where is the nearest branch?",
            "Find ATM locations",
            "What are your branch hours?",
            "I need contact information"
        ],
        'fees_rates_inquiry': [
            "What are your fees?",
            "Show me interest rates",
            "How much does it cost?",
            "What are the charges?"
        ],
        'support_complaint': [
            "I need help with my account",
            "I want to make a complaint",
            "Can I speak to customer service?",
            "I have a problem"
        ],
        'security_fraud': [
            "Is my account secure?",
            "I suspect fraud on my account",
            "How do I change my password?",
            "Report suspicious activity"
        ],
        'bank_information': [
            "Tell me about your bank",
            "What are your contact details?",
            "When was the bank established?",
            "Where is your head office?"
        ],
        'promotions_offers': [
            "What promotions do you have?",
            "Are there any special offers?",
            "Do you have discounts?",
            "What deals are available?"
        ]
    }
    
    return query_templates.get(intent_name, [
        f"Tell me about {keywords[0] if keywords else intent_name}",
        f"I need help with {intent_name.replace('_', ' ')}",
        f"Information about {keywords[0] if keywords else intent_name}"
    ])

if __name__ == "__main__":
    integrate_priority_intents()
