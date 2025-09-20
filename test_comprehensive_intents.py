#!/usr/bin/env python3
"""
Comprehensive Intent Testing Script
Tests all newly integrated banking intents
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_comprehensive_intents():
    """Test all comprehensive banking intents"""
    print("=" * 80)
    print("COMPREHENSIVE INTENT TESTING")
    print("Testing all integrated banking intents for Amantin Financial Services")
    print("=" * 80)
    
    try:
        # Import services
        from app.services.nlp_service import NLPService
        from app.services.chatbot_service import ChatbotService
        
        nlp_service = NLPService()
        chatbot_service = ChatbotService()
        
        # Comprehensive test queries organized by intent
        test_scenarios = {
            'loan_inquiry': {
                'queries': [
                    "I need information about loans",
                    "What personal loans do you offer?", 
                    "How can I apply for a business loan?",
                    "Tell me about mortgage rates",
                    "I want to borrow money for my business"
                ],
                'description': "Loan and borrowing related queries"
            },
            
            'account_inquiry': {
                'queries': [
                    "What types of accounts do you have?",
                    "Tell me about savings accounts",
                    "I want to open a current account",
                    "What are the account fees?",
                    "How much is the minimum balance?"
                ],
                'description': "Account services and information"
            },
            
            'card_inquiry': {
                'queries': [
                    "What credit cards do you offer?",
                    "I need a debit card",
                    "How do I apply for a card?",
                    "What are the card benefits?",
                    "Tell me about visa cards"
                ],
                'description': "Card services and applications"
            },
            
            'digital_banking_inquiry': {
                'queries': [
                    "How does mobile banking work?",
                    "Can I bank online?",
                    "What is your USSD code?",
                    "Tell me about your banking app",
                    "How do I make online payments?"
                ],
                'description': "Digital and mobile banking services"
            },
            
            'branch_atm_inquiry': {
                'queries': [
                    "Where is the nearest branch?",
                    "Find ATM locations for me",
                    "What are your branch hours?",
                    "I need your contact information",
                    "Where can I find an ATM?"
                ],
                'description': "Branch locations and contact information"
            },
            
            'fees_rates_inquiry': {
                'queries': [
                    "What are your fees?",
                    "Show me interest rates",
                    "How much does it cost to maintain an account?",
                    "What are the transaction charges?",
                    "Tell me about loan interest rates"
                ],
                'description': "Fees, charges, and interest rates"
            },
            
            'support_complaint': {
                'queries': [
                    "I need help with my account",
                    "I want to make a complaint",
                    "Can I speak to customer service?",
                    "I have a problem with my transaction",
                    "Help me resolve this issue"
                ],
                'description': "Customer support and complaint handling"
            },
            
            'security_fraud': {
                'queries': [
                    "Is my account secure?",
                    "I suspect fraud on my account",
                    "How do I change my password?",
                    "Report suspicious activity",
                    "What security measures do you have?"
                ],
                'description': "Security and fraud protection"
            },
            
            'bank_information': {
                'queries': [
                    "Tell me about your bank",
                    "What are your contact details?",
                    "When was Amantin bank established?",
                    "Where is your head office?",
                    "What services do you provide?"
                ],
                'description': "General bank information and company details"
            },
            
            'promotions_offers': {
                'queries': [
                    "What promotions do you have?",
                    "Are there any special offers?",
                    "Do you have discounts for new customers?",
                    "What deals are available?",
                    "Tell me about current campaigns"
                ],
                'description': "Current promotions and special offers"
            }
        }
        
        print(f"\\n🧪 Testing {len(test_scenarios)} intent categories with {sum(len(s['queries']) for s in test_scenarios.values())} total queries:")
        
        total_tests = 0
        successful_recognitions = 0
        successful_responses = 0
        
        for intent_name, scenario in test_scenarios.items():
            print(f"\\n{'='*60}")
            print(f"🎯 TESTING: {intent_name.upper()}")
            print(f"Description: {scenario['description']}")
            print(f"{'='*60}")
            
            for i, query in enumerate(scenario['queries'], 1):
                total_tests += 1
                print(f"\\n📝 Test {i}: '{query}'")
                print("-" * 50)
                
                # Test intent recognition
                try:
                    # Use the correct method name based on NLP service implementation
                    if hasattr(nlp_service, 'process_message'):
                        result = nlp_service.process_message(query)
                    elif hasattr(nlp_service, 'recognize_intent'):
                        result = nlp_service.recognize_intent(query)
                    else:
                        # Fallback - try to find the right method
                        methods = [method for method in dir(nlp_service) if 'process' in method.lower() or 'recognize' in method.lower()]
                        print(f"   Available NLP methods: {methods}")
                        result = {'intent': 'unknown', 'confidence': 0.0}
                    
                    detected_intent = result.get('intent', 'unknown')
                    confidence = result.get('confidence', 0.0)
                    
                    if detected_intent == intent_name:
                        print(f"   ✅ Intent Recognition: {detected_intent} (confidence: {confidence:.3f})")
                        successful_recognitions += 1
                    else:
                        print(f"   ⚠️ Intent Recognition: {detected_intent} (expected: {intent_name}, confidence: {confidence:.3f})")
                    
                    # Test chatbot response
                    try:
                        if hasattr(chatbot_service, 'process_message'):
                            response = chatbot_service.process_message(query)
                        elif hasattr(chatbot_service, 'get_response'):
                            response = chatbot_service.get_response(query)
                        else:
                            # Try direct handler if available
                            handler_name = f"_handle_{intent_name}"
                            if hasattr(chatbot_service, handler_name):
                                handler_method = getattr(chatbot_service, handler_name)
                                response = handler_method(query, [])
                            else:
                                response = None
                        
                        if response and response.get('content'):
                            content = response['content']
                            response_confidence = response.get('confidence', 0.0)
                            category = response.get('category', 'unknown')
                            
                            # Show response preview
                            preview = content[:200] + "..." if len(content) > 200 else content
                            print(f"   ✅ Response Generated: {len(content)} chars (confidence: {response_confidence:.3f})")
                            print(f"   📋 Category: {category}")
                            print(f"   💬 Preview: {preview}")
                            
                            # Show suggestions if available
                            suggestions = response.get('suggestions', [])
                            if suggestions:
                                print(f"   💡 Suggestions: {', '.join(suggestions)}")
                            
                            successful_responses += 1
                        else:
                            print(f"   ❌ No response generated")
                            
                    except Exception as e:
                        print(f"   ❌ Error generating response: {e}")
                
                except Exception as e:
                    print(f"   ❌ Error in intent recognition: {e}")
        
        # Summary results
        print(f"\\n" + "=" * 80)
        print("📊 COMPREHENSIVE TEST RESULTS")
        print("=" * 80)
        print(f"Total Tests Executed: {total_tests}")
        print(f"Successful Intent Recognition: {successful_recognitions}/{total_tests} ({(successful_recognitions/total_tests)*100:.1f}%)")
        print(f"Successful Response Generation: {successful_responses}/{total_tests} ({(successful_responses/total_tests)*100:.1f}%)")
        
        if successful_recognitions > total_tests * 0.7:  # 70% success rate
            print("✅ EXCELLENT: Intent recognition is working well!")
        elif successful_recognitions > total_tests * 0.5:  # 50% success rate
            print("⚠️ GOOD: Intent recognition needs some tuning")
        else:
            print("❌ NEEDS WORK: Intent recognition requires attention")
        
        if successful_responses > total_tests * 0.7:  # 70% success rate
            print("✅ EXCELLENT: Response generation is working well!")
        elif successful_responses > total_tests * 0.5:  # 50% success rate
            print("⚠️ GOOD: Response generation needs some tuning")
        else:
            print("❌ NEEDS WORK: Response generation requires attention")
        
        print("\\n💡 RECOMMENDATIONS:")
        if successful_recognitions < total_tests * 0.8:
            print("• Review and refine intent patterns in NLP service")
            print("• Consider adding more training examples for low-performing intents")
        
        if successful_responses < total_tests * 0.8:
            print("• Verify all handler methods are properly integrated")
            print("• Check knowledge base data completeness")
            print("• Test web scraping content availability")
        
        print("• Restart the Flask server to ensure all changes are loaded")
        print("• Test with real users to validate performance")
        
        print("\\n" + "=" * 80)
        print("✅ COMPREHENSIVE TESTING COMPLETE")
        print("Your Amantin Financial Services chatbot now supports advanced banking intents!")
        print("=" * 80)
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()
        
        print("\\n💡 TROUBLESHOOTING:")
        print("• Ensure all services are properly imported")
        print("• Check that integration scripts ran successfully")
        print("• Verify Python environment is correctly configured")
        print("• Restart the application server")

if __name__ == "__main__":
    test_comprehensive_intents()
