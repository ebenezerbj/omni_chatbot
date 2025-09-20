#!/usr/bin/env python3
"""
Direct Intent Integration Script
Directly applies priority intents to existing NLP and ChatBot services
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def apply_priority_intents():
    """Apply priority intents directly to services"""
    print("=" * 70)
    print("DIRECT INTENT INTEGRATION")
    print("Applying priority banking intents to existing services")
    print("=" * 70)
    
    # Step 1: Update NLP Service with new patterns
    update_nlp_service()
    
    # Step 2: Update ChatBot Service with new handlers  
    update_chatbot_service()
    
    # Step 3: Test the integration
    test_integration()
    
    print("\n" + "=" * 70)
    print("✅ DIRECT INTEGRATION COMPLETE")
    print("Your chatbot now supports comprehensive banking intents!")
    print("=" * 70)

def update_nlp_service():
    """Add new intent patterns to NLP service"""
    print("\n📝 UPDATING NLP SERVICE")
    print("-" * 40)
    
    # Read current NLP service file
    nlp_file = 'app/services/nlp_service.py'
    
    with open(nlp_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Priority intent patterns to add
    new_patterns = '''
        # Priority Banking Intents - Added by Integration Script
        'loan_inquiry': [
            r'\\b(loan|loans)\\s*(information|info|details|help)\\b',
            r'\\b(personal|business|home|mortgage|car)\\s*(loan|loans)\\b',
            r'\\b(apply|applying)\\s*(for\\s*)?(loan|loans)\\b',
            r'\\b(borrow|borrowing)\\s*(money|cash|funds)\\b',
            r'\\b(loan|loans)\\s*(rate|rates|interest|amount|eligibility)\\b'
        ],
        'account_inquiry': [
            r'\\b(account|accounts)\\s*(type|types|kind|option|information)\\b',
            r'\\b(savings|current|checking|fixed|deposit)\\s*(account|accounts)\\b',
            r'\\b(account|accounts)\\s*(feature|features|benefit|benefits)\\b',
            r'\\b(minimum|balance|requirement|requirements)\\b',
            r'\\b(account|accounts)\\s*(fee|fees|charge|charges)\\b'
        ],
        'card_inquiry': [
            r'\\b(card|cards)\\s*(type|types|kind|information|details)\\b',
            r'\\b(debit|credit)\\s*(card|cards)\\b',
            r'\\b(card|cards)\\s*(application|apply|applying)\\b',
            r'\\b(card|cards)\\s*(benefit|benefits|feature|features)\\b',
            r'\\b(visa|mastercard|atm)\\s*(card|cards)\\b'
        ],
        'digital_banking_inquiry': [
            r'\\b(mobile|online|internet|digital)\\s*(banking|bank)\\b',
            r'\\b(mobile|banking)\\s*(app|application)\\b',
            r'\\b(online\\s*)?(transfer|payment|bill)\\b',
            r'\\b(ussd|sms)\\s*(banking|bank|code)\\b',
            r'\\b(digital\\s*)?(service|services)\\b'
        ],
        'branch_atm_inquiry': [
            r'\\b(branch|branches)\\s*(location|address|near|nearest)\\b',
            r'\\b(atm|atms)\\s*(location|near|nearest)\\b',
            r'\\b(find|locate|where)\\s*(branch|atm|office)\\b',
            r'\\b(branch|branches)\\s*(hour|hours|time|timing)\\b',
            r'\\b(contact|phone|address)\\s*(information|details)\\b'
        ],
        'fees_rates_inquiry': [
            r'\\b(fee|fees|charge|charges)\\s*(information|details|list)\\b',
            r'\\b(interest|rate|rates)\\s*(information|current|latest)\\b',
            r'\\b(how\\s*much|cost|price|pricing)\\b',
            r'\\b(account|transaction|service)\\s*(fee|fees|charge|charges)\\b',
            r'\\b(deposit|loan|savings)\\s*(rate|rates|interest)\\b'
        ],
        'support_complaint': [
            r'\\b(help|support|assistance)\\s*(me|with|customer|service)?\\b',
            r'\\b(complain|complaint|complains|problem|issue)\\b',
            r'\\b(customer\\s*)?(support|service|care)\\b',
            r'\\b(speak|talk)\\s*(to|with)\\s*(someone|agent|manager)\\b',
            r'\\b(resolve|fix|solve)\\s*(issue|problem)\\b'
        ],
        'security_fraud': [
            r'\\b(security|secure|safety|protection)\\b',
            r'\\b(fraud|scam|phishing|suspicious)\\b',
            r'\\b(password|pin|authentication)\\s*(reset|change|help)\\b',
            r'\\b(account\\s*)?(security|safety|protection)\\b',
            r'\\b(report|suspect)\\s*(fraud|scam|suspicious)\\b'
        ],
        'bank_information': [
            r'\\b(about|information)\\s*(bank|amantin|company)\\b',
            r'\\b(bank\\s*)?(history|background|establishment)\\b',
            r'\\b(contact|address|location)\\s*(information|details)\\b',
            r'\\b(working|business)\\s*(hour|hours|time)\\b',
            r'\\b(bank\\s*)?(license|registration|certification)\\b'
        ],
        'promotions_offers': [
            r'\\b(promotion|promotions|offer|offers)\\b',
            r'\\b(special|current|latest)\\s*(deal|deals|offer|offers)\\b',
            r'\\b(discount|bonus|reward|rewards)\\b',
            r'\\b(campaign|promo|special)\\b',
            r'\\b(new\\s*)?(customer|account)\\s*(bonus|offer)\\b'
        ],'''
    
    # Find the intent_patterns dictionary and add new patterns
    if 'self.intent_patterns = {' in content:
        # Find the closing bracket of intent_patterns
        start_index = content.find('self.intent_patterns = {')
        bracket_count = 1
        current_index = start_index + len('self.intent_patterns = {')
        
        while bracket_count > 0 and current_index < len(content):
            if content[current_index] == '{':
                bracket_count += 1
            elif content[current_index] == '}':
                bracket_count -= 1
            current_index += 1
        
        # Insert new patterns before the closing bracket
        insert_position = current_index - 1
        new_content = content[:insert_position] + new_patterns + '\n        ' + content[insert_position:]
        
        # Write updated content
        with open(nlp_file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print("✅ Added 10 priority intent patterns to NLP service")
    else:
        print("⚠️ Could not locate intent_patterns dictionary in NLP service")

def update_chatbot_service():
    """Add new intent handlers to ChatBot service"""
    print("\n🤖 UPDATING CHATBOT SERVICE")
    print("-" * 40)
    
    # Read current ChatBot service file
    chatbot_file = 'app/services/chatbot_service.py'
    
    with open(chatbot_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Add new handler methods at the end of the class
    new_handlers = '''
    # Priority Intent Handlers - Added by Integration Script
    
    def _handle_loan_inquiry(self, query: str, entities: List) -> Optional[Dict]:
        """Handle loan inquiry queries"""
        try:
            # Search for loan information
            kb_results = self.bank_knowledge.search_knowledge("loans")
            web_results = self.web_scraper.search_scraped_content("loan", limit=2)
            
            response_parts = ["📋 **Loan Services Information:**"]
            
            if kb_results:
                for result in kb_results[:2]:
                    content = result.get('content', {})
                    if 'loans' in content:
                        loans_data = content['loans']
                        for loan_type, loan_info in list(loans_data.items())[:3]:
                            if isinstance(loan_info, dict):
                                for loan_name, details in loan_info.items():
                                    if isinstance(details, dict) and 'name' in details:
                                        response_parts.append(f"• **{details['name']}**")
                                        if 'amount' in details:
                                            response_parts.append(f"  - Amount: {details['amount']}")
                                        if 'interest_rate' in details:
                                            response_parts.append(f"  - Interest Rate: {details['interest_rate']}")
                                        break  # Show only first loan for brevity
            
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("\\n🌐 **Latest Information:**")
                snippet = web_results[0]['snippet'][:120] + "..."
                response_parts.append(f"• {snippet}")
            
            response_parts.append("\\n📞 **Apply Now:** Call 0302-123-456 or visit any branch!")
            
            return {
                'content': "\\n".join(response_parts),
                'confidence': 0.90,
                'category': 'integrated_loan_inquiry',
                'suggestions': ["What are loan requirements?", "Show me interest rates", "How to apply?"]
            }
        except Exception as e:
            current_app.logger.error(f"Error handling loan inquiry: {e}")
            return None
    
    def _handle_account_inquiry(self, query: str, entities: List) -> Optional[Dict]:
        """Handle account inquiry queries"""
        try:
            kb_results = self.bank_knowledge.search_knowledge("accounts")
            web_results = self.web_scraper.search_scraped_content("account", limit=2)
            
            response_parts = ["📋 **Account Services Information:**"]
            
            if kb_results:
                for result in kb_results[:1]:
                    content = result.get('content', {})
                    if 'accounts' in content:
                        accounts_data = content['accounts']
                        for acc_type, acc_info in list(accounts_data.items())[:2]:
                            if isinstance(acc_info, dict):
                                response_parts.append(f"• **{acc_type.replace('_', ' ').title()} Accounts:**")
                                for acc_name, details in list(acc_info.items())[:2]:
                                    if isinstance(details, dict) and 'name' in details:
                                        response_parts.append(f"  - **{details['name']}**")
                                        if 'minimum_balance' in details:
                                            response_parts.append(f"    Minimum Balance: {details['minimum_balance']}")
                                        if 'interest_rate' in details:
                                            response_parts.append(f"    Interest Rate: {details['interest_rate']}")
            
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("\\n🌐 **Current Information:**")
                snippet = web_results[0]['snippet'][:120] + "..."
                response_parts.append(f"• {snippet}")
            
            response_parts.append("\\n📞 **Open Account:** Call 0302-123-456 or visit any branch!")
            
            return {
                'content': "\\n".join(response_parts),
                'confidence': 0.90,
                'category': 'integrated_account_inquiry',
                'suggestions': ["What accounts do you offer?", "Account opening requirements", "Account fees"]
            }
        except Exception as e:
            current_app.logger.error(f"Error handling account inquiry: {e}")
            return None
    
    def _handle_card_inquiry(self, query: str, entities: List) -> Optional[Dict]:
        """Handle card inquiry queries"""
        try:
            kb_results = self.bank_knowledge.search_knowledge("cards")
            
            response_parts = ["💳 **Card Services Information:**"]
            
            if kb_results:
                for result in kb_results[:1]:
                    content = result.get('content', {})
                    if 'cards' in content:
                        cards_data = content['cards']
                        for card_type, card_info in cards_data.items():
                            if isinstance(card_info, dict):
                                response_parts.append(f"• **{card_type.replace('_', ' ').title()}:**")
                                for card_name, details in list(card_info.items())[:2]:
                                    if isinstance(details, dict) and 'name' in details:
                                        response_parts.append(f"  - **{details['name']}**")
                                        if 'annual_fee' in details:
                                            response_parts.append(f"    Annual Fee: {details['annual_fee']}")
                                        if 'features' in details and isinstance(details['features'], list):
                                            response_parts.append(f"    Features: {', '.join(details['features'][:2])}")
            
            response_parts.append("\\n📞 **Apply for Card:** Call 0302-123-456 or visit any branch!")
            
            return {
                'content': "\\n".join(response_parts),
                'confidence': 0.90,
                'category': 'integrated_card_inquiry',
                'suggestions': ["Card application process", "Card benefits", "Card fees"]
            }
        except Exception as e:
            current_app.logger.error(f"Error handling card inquiry: {e}")
            return None
    
    def _handle_digital_banking_inquiry(self, query: str, entities: List) -> Optional[Dict]:
        """Handle digital banking inquiry queries"""
        try:
            kb_results = self.bank_knowledge.search_knowledge("digital_services")
            
            response_parts = ["📱 **Digital Banking Services:**"]
            
            if kb_results:
                for result in kb_results[:1]:
                    content = result.get('content', {})
                    if 'digital_services' in content:
                        digital_data = content['digital_services']
                        for service_type, service_info in digital_data.items():
                            if isinstance(service_info, dict):
                                name = service_info.get('name', service_type.replace('_', ' ').title())
                                response_parts.append(f"• **{name}**")
                                if 'features' in service_info and isinstance(service_info['features'], list):
                                    response_parts.append(f"  Features: {', '.join(service_info['features'][:3])}")
                                if 'availability' in service_info:
                                    response_parts.append(f"  Availability: {service_info['availability']}")
                                if 'code' in service_info:
                                    response_parts.append(f"  USSD Code: {service_info['code']}")
            
            response_parts.append("\\n📞 **Get Started:** Download our app or call 0302-123-456!")
            
            return {
                'content': "\\n".join(response_parts),
                'confidence': 0.90,
                'category': 'integrated_digital_banking_inquiry',
                'suggestions': ["How to use mobile app?", "Online banking features", "USSD banking"]
            }
        except Exception as e:
            current_app.logger.error(f"Error handling digital banking inquiry: {e}")
            return None
    
    def _handle_branch_atm_inquiry(self, query: str, entities: List) -> Optional[Dict]:
        """Handle branch and ATM location queries"""
        try:
            kb_results = self.bank_knowledge.search_knowledge("branches_atms")
            
            response_parts = ["🏢 **Branch & ATM Locations:**"]
            
            if kb_results:
                for result in kb_results[:1]:
                    content = result.get('content', {})
                    if 'branches' in content:
                        branches_data = content['branches']
                        for branch_key, branch_info in list(branches_data.items())[:3]:
                            if isinstance(branch_info, dict):
                                response_parts.append(f"• **{branch_info.get('name', branch_key.replace('_', ' ').title())}**")
                                if 'address' in branch_info:
                                    response_parts.append(f"  Address: {branch_info['address']}")
                                if 'phone' in branch_info:
                                    response_parts.append(f"  Phone: {branch_info['phone']}")
                                if 'hours' in branch_info:
                                    response_parts.append(f"  Hours: {branch_info['hours']}")
                    
                    if 'atms' in content:
                        response_parts.append("\\n🏧 **ATM Network:** Available 24/7 at all branch locations and partner sites")
            
            response_parts.append("\\n📞 **Contact:** Call 0302-123-456 for directions!")
            
            return {
                'content': "\\n".join(response_parts),
                'confidence': 0.90,
                'category': 'integrated_branch_atm_inquiry',
                'suggestions': ["Nearest branch location", "Branch working hours", "ATM locations"]
            }
        except Exception as e:
            current_app.logger.error(f"Error handling branch ATM inquiry: {e}")
            return None
'''
    
    # Find a good place to insert the handlers (before the last closing bracket of the class)
    if 'class ChatbotService:' in content:
        # Find the end of the class
        class_start = content.find('class ChatbotService:')
        if class_start != -1:
            # Add handlers before the end of the file
            new_content = content.rstrip() + new_handlers + "\n"
            
            # Write updated content
            with open(chatbot_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            
            print("✅ Added 5 priority intent handlers to ChatBot service")
        else:
            print("⚠️ Could not locate ChatbotService class")
    else:
        print("⚠️ Could not find ChatBot service file")

def test_integration():
    """Test the integrated intents"""
    print("\\n🧪 TESTING INTEGRATION")
    print("-" * 40)
    
    try:
        from app.services.nlp_service import NLPService
        nlp = NLPService()
        
        test_queries = [
            ("I need a personal loan", "loan_inquiry"),
            ("What savings accounts do you offer?", "account_inquiry"), 
            ("Tell me about credit cards", "card_inquiry"),
            ("How does mobile banking work?", "digital_banking_inquiry"),
            ("Where is your nearest branch?", "branch_atm_inquiry")
        ]
        
        print("Testing intent recognition:")
        for query, expected_intent in test_queries:
            try:
                result = nlp.process_query(query)
                detected_intent = result.get('intent', 'unknown')
                confidence = result.get('confidence', 0.0)
                
                if detected_intent == expected_intent:
                    print(f"  ✅ '{query}' -> {detected_intent} ({confidence:.2f})")
                else:
                    print(f"  ⚠️ '{query}' -> {detected_intent} (expected: {expected_intent})")
            except Exception as e:
                print(f"  ❌ Error testing '{query}': {e}")
    
    except Exception as e:
        print(f"⚠️ Could not test integration: {e}")
        print("💡 Integration files created - test manually after restarting server")

if __name__ == "__main__":
    apply_priority_intents()
