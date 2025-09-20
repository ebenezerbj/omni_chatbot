#!/usr/bin/env python3
"""
Comprehensive Intents and Handlers for Amantin Financial Services Chatbot
Auto-generated from bank knowledge base and website content analysis
Generated on: 20/09/2025 
06:56 am
"""

from typing import Dict, List, Optional
from flask import current_app

# =============================================================================
# INTENT PATTERNS FOR NLP SERVICE
# =============================================================================

NEW_INTENT_PATTERNS = {
    'bank_information': [
        r'\b(bank|information)\b',
        r'\b(bank|information)\s*(help|information|service|support)\b',
    ],
    'about_bank': [
        r'\b(about|bank)\b',
        r'\b(about|bank)\s*(help|information|service|support)\b',
    ],
    'company_info': [
        r'\b(company|info)\b',
        r'\b(company|info)\s*(help|information|service|support)\b',
    ],
    'account_services': [
        r'\b(account|accounts)\s*(service|services|help|support|information)\b',
        r'\b(open|opening|create|creating)\s*(account|accounts)\b',
        r'\b(manage|managing|account|accounts)\s*(management)\b',
        r'\b(account|accounts)\s*(type|types|kind|kinds|option|options)\b',
        r'\b(savings|current|checking|fixed|deposit)\s*(account|accounts)\b',
    ],
    'loan_services': [
        r'\b(account|accounts)\s*(service|services|help|support|information)\b',
        r'\b(open|opening|create|creating)\s*(account|accounts)\b',
        r'\b(manage|managing|account|accounts)\s*(management)\b',
        r'\b(account|accounts)\s*(type|types|kind|kinds|option|options)\b',
        r'\b(savings|current|checking|fixed|deposit)\s*(account|accounts)\b',
    ],
    'card_services': [
        r'\b(account|accounts)\s*(service|services|help|support|information)\b',
        r'\b(open|opening|create|creating)\s*(account|accounts)\b',
        r'\b(manage|managing|account|accounts)\s*(management)\b',
        r'\b(account|accounts)\s*(type|types|kind|kinds|option|options)\b',
        r'\b(savings|current|checking|fixed|deposit)\s*(account|accounts)\b',
    ],
    'product_inquiry': [
        r'\b(fee|fees|charge|charges|cost|costs)\s*(information|info|inquiry|question)\b',
        r'\b(how\s*much|cost|price|pricing)\s*(fee|fees|charge|charges)\b',
        r'\b(account|transaction|service|card)\s*(fee|fees|charge|charges)\b',
        r'\b(bank|banking)\s*(fee|fees|charge|charges|cost|costs)\b',
    ],
    'policy_inquiry': [
        r'\b(fee|fees|charge|charges|cost|costs)\s*(information|info|inquiry|question)\b',
        r'\b(how\s*much|cost|price|pricing)\s*(fee|fees|charge|charges)\b',
        r'\b(account|transaction|service|card)\s*(fee|fees|charge|charges)\b',
        r'\b(bank|banking)\s*(fee|fees|charge|charges|cost|costs)\b',
    ],
    'procedure_inquiry': [
        r'\b(fee|fees|charge|charges|cost|costs)\s*(information|info|inquiry|question)\b',
        r'\b(how\s*much|cost|price|pricing)\s*(fee|fees|charge|charges)\b',
        r'\b(account|transaction|service|card)\s*(fee|fees|charge|charges)\b',
        r'\b(bank|banking)\s*(fee|fees|charge|charges|cost|costs)\b',
    ],
    'account_opening_requirements': [
        r'\b(account|accounts)\s*(service|services|help|support|information)\b',
        r'\b(open|opening|create|creating)\s*(account|accounts)\b',
        r'\b(manage|managing|account|accounts)\s*(management)\b',
        r'\b(account|accounts)\s*(type|types|kind|kinds|option|options)\b',
        r'\b(savings|current|checking|fixed|deposit)\s*(account|accounts)\b',
    ],
    'fees_inquiry': [
        r'\b(fee|fees|charge|charges|cost|costs)\s*(information|info|inquiry|question)\b',
        r'\b(how\s*much|cost|price|pricing)\s*(fee|fees|charge|charges)\b',
        r'\b(account|transaction|service|card)\s*(fee|fees|charge|charges)\b',
        r'\b(bank|banking)\s*(fee|fees|charge|charges|cost|costs)\b',
    ],
    'rates_inquiry': [
        r'\b(fee|fees|charge|charges|cost|costs)\s*(information|info|inquiry|question)\b',
        r'\b(how\s*much|cost|price|pricing)\s*(fee|fees|charge|charges)\b',
        r'\b(account|transaction|service|card)\s*(fee|fees|charge|charges)\b',
        r'\b(bank|banking)\s*(fee|fees|charge|charges|cost|costs)\b',
    ],
    'pricing_information': [
        r'\b(pricing|information)\b',
        r'\b(pricing|information)\s*(help|information|service|support)\b',
    ],
    'branch_locator': [
        r'\b(branch|branches)\s*(location|locations|address|addresses)\b',
        r'\b(find|locate|where)\s*(branch|branches|office|offices)\b',
        r'\b(near|nearest|close|closest)\s*(branch|branches)\b',
        r'\b(branch|branches)\s*(hour|hours|time|times)\b',
        r'\b(contact|phone|email)\s*(information|info|detail|details)\b',
    ],
    'atm_locator': [
        r'\b(branch|branches)\s*(location|locations|address|addresses)\b',
        r'\b(find|locate|where)\s*(branch|branches|office|offices)\b',
        r'\b(near|nearest|close|closest)\s*(branch|branches)\b',
        r'\b(branch|branches)\s*(hour|hours|time|times)\b',
        r'\b(contact|phone|email)\s*(information|info|detail|details)\b',
    ],
    'location_services': [
        r'\b(account|accounts)\s*(service|services|help|support|information)\b',
        r'\b(open|opening|create|creating)\s*(account|accounts)\b',
        r'\b(manage|managing|account|accounts)\s*(management)\b',
        r'\b(account|accounts)\s*(type|types|kind|kinds|option|options)\b',
        r'\b(savings|current|checking|fixed|deposit)\s*(account|accounts)\b',
    ],
    'contact_information': [
        r'\b(contact|information)\b',
        r'\b(contact|information)\s*(help|information|service|support)\b',
    ],
    'digital_banking': [
        r'\b(mobile|online|digital|internet)\s*(banking|bank|service|services)\b',
        r'\b(mobile|banking|bank)\s*(app|application)\b',
        r'\b(online|internet)\s*(banking|bank|account|accounts)\b',
        r'\b(digital|electronic)\s*(payment|payments|transfer|transfers)\b',
        r'\b(ussd|sms)\s*(banking|bank|service|services)\b',
    ],
    'mobile_banking': [
        r'\b(mobile|online|digital|internet)\s*(banking|bank|service|services)\b',
        r'\b(mobile|banking|bank)\s*(app|application)\b',
        r'\b(online|internet)\s*(banking|bank|account|accounts)\b',
        r'\b(digital|electronic)\s*(payment|payments|transfer|transfers)\b',
        r'\b(ussd|sms)\s*(banking|bank|service|services)\b',
    ],
    'online_banking': [
        r'\b(mobile|online|digital|internet)\s*(banking|bank|service|services)\b',
        r'\b(mobile|banking|bank)\s*(app|application)\b',
        r'\b(online|internet)\s*(banking|bank|account|accounts)\b',
        r'\b(digital|electronic)\s*(payment|payments|transfer|transfers)\b',
        r'\b(ussd|sms)\s*(banking|bank|service|services)\b',
    ],
    'ussd_services': [
        r'\b(account|accounts)\s*(service|services|help|support|information)\b',
        r'\b(open|opening|create|creating)\s*(account|accounts)\b',
        r'\b(manage|managing|account|accounts)\s*(management)\b',
        r'\b(account|accounts)\s*(type|types|kind|kinds|option|options)\b',
        r'\b(savings|current|checking|fixed|deposit)\s*(account|accounts)\b',
    ],
    'security_inquiry': [
        r'\b(fee|fees|charge|charges|cost|costs)\s*(information|info|inquiry|question)\b',
        r'\b(how\s*much|cost|price|pricing)\s*(fee|fees|charge|charges)\b',
        r'\b(account|transaction|service|card)\s*(fee|fees|charge|charges)\b',
        r'\b(bank|banking)\s*(fee|fees|charge|charges|cost|costs)\b',
    ],
    'fraud_protection': [
        r'\b(fraud|protection)\b',
        r'\b(fraud|protection)\s*(help|information|service|support)\b',
    ],
    'account_security': [
        r'\b(account|accounts)\s*(service|services|help|support|information)\b',
        r'\b(open|opening|create|creating)\s*(account|accounts)\b',
        r'\b(manage|managing|account|accounts)\s*(management)\b',
        r'\b(account|accounts)\s*(type|types|kind|kinds|option|options)\b',
        r'\b(savings|current|checking|fixed|deposit)\s*(account|accounts)\b',
    ],
    'compliance_inquiry': [
        r'\b(fee|fees|charge|charges|cost|costs)\s*(information|info|inquiry|question)\b',
        r'\b(how\s*much|cost|price|pricing)\s*(fee|fees|charge|charges)\b',
        r'\b(account|transaction|service|card)\s*(fee|fees|charge|charges)\b',
        r'\b(bank|banking)\s*(fee|fees|charge|charges|cost|costs)\b',
    ],
    'regulatory_information': [
        r'\b(regulatory|information)\b',
        r'\b(regulatory|information)\s*(help|information|service|support)\b',
    ],
    'customer_support': [
        r'\b(help|support|assistance|customer)\s*(service|support)\b',
        r'\b(complain|complaint|complains|complaints|problem|problems)\b',
        r'\b(contact|call|phone|email|chat)\s*(support|help|service)\b',
        r'\b(issue|issues|trouble|difficulty)\s*(with|account|service)\b',
    ],
    'help_services': [
        r'\b(account|accounts)\s*(service|services|help|support|information)\b',
        r'\b(open|opening|create|creating)\s*(account|accounts)\b',
        r'\b(manage|managing|account|accounts)\s*(management)\b',
        r'\b(account|accounts)\s*(type|types|kind|kinds|option|options)\b',
        r'\b(savings|current|checking|fixed|deposit)\s*(account|accounts)\b',
    ],
    'complaint_services': [
        r'\b(account|accounts)\s*(service|services|help|support|information)\b',
        r'\b(open|opening|create|creating)\s*(account|accounts)\b',
        r'\b(manage|managing|account|accounts)\s*(management)\b',
        r'\b(account|accounts)\s*(type|types|kind|kinds|option|options)\b',
        r'\b(savings|current|checking|fixed|deposit)\s*(account|accounts)\b',
    ],
    'current_promotions': [
        r'\b(current|promotions)\b',
        r'\b(current|promotions)\s*(help|information|service|support)\b',
    ],
    'offers_inquiry': [
        r'\b(fee|fees|charge|charges|cost|costs)\s*(information|info|inquiry|question)\b',
        r'\b(how\s*much|cost|price|pricing)\s*(fee|fees|charge|charges)\b',
        r'\b(account|transaction|service|card)\s*(fee|fees|charge|charges)\b',
        r'\b(bank|banking)\s*(fee|fees|charge|charges|cost|costs)\b',
    ],
    'special_deals': [
        r'\b(special|deals)\b',
        r'\b(special|deals)\s*(help|information|service|support)\b',
    ],
    'faq_inquiry': [
        r'\b(fee|fees|charge|charges|cost|costs)\s*(information|info|inquiry|question)\b',
        r'\b(how\s*much|cost|price|pricing)\s*(fee|fees|charge|charges)\b',
        r'\b(account|transaction|service|card)\s*(fee|fees|charge|charges)\b',
        r'\b(bank|banking)\s*(fee|fees|charge|charges|cost|costs)\b',
    ],
    'common_questions': [
        r'\b(common|questions)\b',
        r'\b(common|questions)\s*(help|information|service|support)\b',
    ],

}

# =============================================================================
# INTENT RESPONSE TEMPLATES
# =============================================================================

INTENT_RESPONSE_TEMPLATES = {
    "bank_information": """I can help you with bank information. What specific information would you like to know?""",
    "about_bank": """I can help you with about bank. What specific information would you like to know?""",
    "company_info": """I can help you with company info. What specific information would you like to know?""",
    "account_services": """I can help you with account services! We offer savings accounts, current accounts, and fixed deposits with competitive rates and great features.""",
    "loan_services": """I'm here to assist with loan services! We provide personal loans, business loans, mortgages, and asset financing with flexible terms.""",
    "card_services": """I can help with card services! We offer debit and credit cards with various benefits and convenient payment options.""",
    "product_inquiry": """I can help you with product inquiry. What specific information would you like to know?""",
    "policy_inquiry": """I can help you with policy inquiry. What specific information would you like to know?""",
    "procedure_inquiry": """I can help you with procedure inquiry. What specific information would you like to know?""",
    "account_opening_requirements": """I can help you with account opening requirements. What specific information would you like to know?""",
    "fees_inquiry": """I can provide information about our fees and charges! We maintain transparent pricing for all our services.""",
    "rates_inquiry": """I can share our current interest rates! We offer competitive rates for deposits and loans.""",
    "pricing_information": """I can help you with pricing information. What specific information would you like to know?""",
    "branch_locator": """I can help you find our branch locations! We have convenient branches and ATMs across Ghana to serve you better.""",
    "atm_locator": """I can help you with atm locator. What specific information would you like to know?""",
    "location_services": """I can help you with location services. What specific information would you like to know?""",
    "contact_information": """I can help you with contact information. What specific information would you like to know?""",
    "digital_banking": """I can guide you through our digital banking services! Our mobile app and online banking provide 24/7 access to your accounts.""",
    "mobile_banking": """I can help you with mobile banking. What specific information would you like to know?""",
    "online_banking": """I can help you with online banking. What specific information would you like to know?""",
    "ussd_services": """I can help you with ussd services. What specific information would you like to know?""",
    "security_inquiry": """I can help with security and account protection! We have robust measures to keep your banking safe and secure.""",
    "fraud_protection": """I can help you with fraud protection. What specific information would you like to know?""",
    "account_security": """I can help you with account security. What specific information would you like to know?""",
    "compliance_inquiry": """I can help you with compliance inquiry. What specific information would you like to know?""",
    "regulatory_information": """I can help you with regulatory information. What specific information would you like to know?""",
    "customer_support": """I'm here to provide customer support! I can help resolve issues and connect you with the right resources.""",
    "help_services": """I can help you with help services. What specific information would you like to know?""",
    "complaint_services": """I can help you with complaint services. What specific information would you like to know?""",
    "current_promotions": """I can help you with current promotions. What specific information would you like to know?""",
    "offers_inquiry": """I can help you with offers inquiry. What specific information would you like to know?""",
    "special_deals": """I can help you with special deals. What specific information would you like to know?""",
    "faq_inquiry": """I can help you with faq inquiry. What specific information would you like to know?""",
    "common_questions": """I can help you with common questions. What specific information would you like to know?""",

}

# =============================================================================
# HANDLER METHODS FOR CHATBOT SERVICE
# =============================================================================

def get_comprehensive_handlers():
    """Returns all comprehensive handler methods as strings"""
    handlers = {
        "bank_information": """def _handle_bank_information(self, query: str, entities: List) -> Optional[Dict]:
        """Handle bank_information queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for bank_info information
            kb_results = self.bank_knowledge.search_knowledge("bank info")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'bank_info':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "bank_information")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("bank info", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with bank information. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_bank_information',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling bank_information query: {e}")
            return None""",
        "about_bank": """def _handle_about_bank(self, query: str, entities: List) -> Optional[Dict]:
        """Handle about_bank queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for bank_info information
            kb_results = self.bank_knowledge.search_knowledge("bank info")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'bank_info':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "about_bank")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("bank info", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with about bank. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_about_bank',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling about_bank query: {e}")
            return None""",
        "company_info": """def _handle_company_info(self, query: str, entities: List) -> Optional[Dict]:
        """Handle company_info queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for bank_info information
            kb_results = self.bank_knowledge.search_knowledge("bank info")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'bank_info':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "company_info")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("bank info", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with company info. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_company_info',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling company_info query: {e}")
            return None""",
        "account_services": """def _handle_account_services(self, query: str, entities: List) -> Optional[Dict]:
        """Handle account_services queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for products_services information
            kb_results = self.bank_knowledge.search_knowledge("products services")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'products_services':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "account_services")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("products services", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with account services! We offer savings accounts, current accounts, and fixed deposits with competitive rates and great features.")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_account_services',
                'suggestions': ['What types of accounts do you offer?', 'How do I open an account?', 'What are the account fees?']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling account_services query: {e}")
            return None""",
        "loan_services": """def _handle_loan_services(self, query: str, entities: List) -> Optional[Dict]:
        """Handle loan_services queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for products_services information
            kb_results = self.bank_knowledge.search_knowledge("products services")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'products_services':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "loan_services")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("products services", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I'm here to assist with loan services! We provide personal loans, business loans, mortgages, and asset financing with flexible terms.")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_loan_services',
                'suggestions': ['What loan types are available?', 'How do I apply for a loan?', 'What are the interest rates?']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling loan_services query: {e}")
            return None""",
        "card_services": """def _handle_card_services(self, query: str, entities: List) -> Optional[Dict]:
        """Handle card_services queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for products_services information
            kb_results = self.bank_knowledge.search_knowledge("products services")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'products_services':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "card_services")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("products services", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help with card services! We offer debit and credit cards with various benefits and convenient payment options.")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_card_services',
                'suggestions': ['What cards do you offer?', 'How do I apply for a card?', 'What are the card benefits?']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling card_services query: {e}")
            return None""",
        "product_inquiry": """def _handle_product_inquiry(self, query: str, entities: List) -> Optional[Dict]:
        """Handle product_inquiry queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for products_services information
            kb_results = self.bank_knowledge.search_knowledge("products services")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'products_services':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "product_inquiry")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("products services", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with product inquiry. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_product_inquiry',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling product_inquiry query: {e}")
            return None""",
        "policy_inquiry": """def _handle_policy_inquiry(self, query: str, entities: List) -> Optional[Dict]:
        """Handle policy_inquiry queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for policies information
            kb_results = self.bank_knowledge.search_knowledge("policies")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'policies':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "policy_inquiry")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("policies", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with policy inquiry. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_policy_inquiry',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling policy_inquiry query: {e}")
            return None""",
        "procedure_inquiry": """def _handle_procedure_inquiry(self, query: str, entities: List) -> Optional[Dict]:
        """Handle procedure_inquiry queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for policies information
            kb_results = self.bank_knowledge.search_knowledge("policies")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'policies':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "procedure_inquiry")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("policies", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with procedure inquiry. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_procedure_inquiry',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling procedure_inquiry query: {e}")
            return None""",
        "account_opening_requirements": """def _handle_account_opening_requirements(self, query: str, entities: List) -> Optional[Dict]:
        """Handle account_opening_requirements queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for policies information
            kb_results = self.bank_knowledge.search_knowledge("policies")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'policies':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "account_opening_requirements")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("policies", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with account opening requirements. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_account_opening_requirements',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling account_opening_requirements query: {e}")
            return None""",
        "fees_inquiry": """def _handle_fees_inquiry(self, query: str, entities: List) -> Optional[Dict]:
        """Handle fees_inquiry queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for fees_rates information
            kb_results = self.bank_knowledge.search_knowledge("fees rates")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'fees_rates':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "fees_inquiry")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("fees rates", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can provide information about our fees and charges! We maintain transparent pricing for all our services.")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_fees_inquiry',
                'suggestions': ['What are account fees?', 'Are there transaction charges?', 'How can I avoid fees?']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling fees_inquiry query: {e}")
            return None""",
        "rates_inquiry": """def _handle_rates_inquiry(self, query: str, entities: List) -> Optional[Dict]:
        """Handle rates_inquiry queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for fees_rates information
            kb_results = self.bank_knowledge.search_knowledge("fees rates")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'fees_rates':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "rates_inquiry")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("fees rates", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can share our current interest rates! We offer competitive rates for deposits and loans.")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_rates_inquiry',
                'suggestions': ['What are current deposit rates?', 'What are loan interest rates?', 'Do rates change often?']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling rates_inquiry query: {e}")
            return None""",
        "pricing_information": """def _handle_pricing_information(self, query: str, entities: List) -> Optional[Dict]:
        """Handle pricing_information queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for fees_rates information
            kb_results = self.bank_knowledge.search_knowledge("fees rates")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'fees_rates':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "pricing_information")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("fees rates", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with pricing information. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_pricing_information',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling pricing_information query: {e}")
            return None""",
        "branch_locator": """def _handle_branch_locator(self, query: str, entities: List) -> Optional[Dict]:
        """Handle branch_locator queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for branches_atms information
            kb_results = self.bank_knowledge.search_knowledge("branches atms")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'branches_atms':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "branch_locator")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("branches atms", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you find our branch locations! We have convenient branches and ATMs across Ghana to serve you better.")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_branch_locator',
                'suggestions': ['Where is the nearest branch?', 'What are the branch hours?', 'Do you have weekend service?']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling branch_locator query: {e}")
            return None""",
        "atm_locator": """def _handle_atm_locator(self, query: str, entities: List) -> Optional[Dict]:
        """Handle atm_locator queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for branches_atms information
            kb_results = self.bank_knowledge.search_knowledge("branches atms")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'branches_atms':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "atm_locator")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("branches atms", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with atm locator. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_atm_locator',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling atm_locator query: {e}")
            return None""",
        "location_services": """def _handle_location_services(self, query: str, entities: List) -> Optional[Dict]:
        """Handle location_services queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for branches_atms information
            kb_results = self.bank_knowledge.search_knowledge("branches atms")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'branches_atms':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "location_services")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("branches atms", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with location services. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_location_services',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling location_services query: {e}")
            return None""",
        "contact_information": """def _handle_contact_information(self, query: str, entities: List) -> Optional[Dict]:
        """Handle contact_information queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for branches_atms information
            kb_results = self.bank_knowledge.search_knowledge("branches atms")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'branches_atms':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "contact_information")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("branches atms", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with contact information. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_contact_information',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling contact_information query: {e}")
            return None""",
        "digital_banking": """def _handle_digital_banking(self, query: str, entities: List) -> Optional[Dict]:
        """Handle digital_banking queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for digital_services information
            kb_results = self.bank_knowledge.search_knowledge("digital services")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'digital_services':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "digital_banking")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("digital services", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can guide you through our digital banking services! Our mobile app and online banking provide 24/7 access to your accounts.")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_digital_banking',
                'suggestions': ['How do I download the app?', 'What can I do online?', 'Is mobile banking secure?']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling digital_banking query: {e}")
            return None""",
        "mobile_banking": """def _handle_mobile_banking(self, query: str, entities: List) -> Optional[Dict]:
        """Handle mobile_banking queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for digital_services information
            kb_results = self.bank_knowledge.search_knowledge("digital services")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'digital_services':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "mobile_banking")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("digital services", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with mobile banking. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_mobile_banking',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling mobile_banking query: {e}")
            return None""",
        "online_banking": """def _handle_online_banking(self, query: str, entities: List) -> Optional[Dict]:
        """Handle online_banking queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for digital_services information
            kb_results = self.bank_knowledge.search_knowledge("digital services")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'digital_services':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "online_banking")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("digital services", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with online banking. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_online_banking',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling online_banking query: {e}")
            return None""",
        "ussd_services": """def _handle_ussd_services(self, query: str, entities: List) -> Optional[Dict]:
        """Handle ussd_services queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for digital_services information
            kb_results = self.bank_knowledge.search_knowledge("digital services")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'digital_services':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "ussd_services")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("digital services", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with ussd services. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_ussd_services',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling ussd_services query: {e}")
            return None""",
        "security_inquiry": """def _handle_security_inquiry(self, query: str, entities: List) -> Optional[Dict]:
        """Handle security_inquiry queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for security information
            kb_results = self.bank_knowledge.search_knowledge("security")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'security':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "security_inquiry")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("security", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help with security and account protection! We have robust measures to keep your banking safe and secure.")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_security_inquiry',
                'suggestions': ['How do you protect accounts?', 'What if I suspect fraud?', 'How do I change my PIN?']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling security_inquiry query: {e}")
            return None""",
        "fraud_protection": """def _handle_fraud_protection(self, query: str, entities: List) -> Optional[Dict]:
        """Handle fraud_protection queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for security information
            kb_results = self.bank_knowledge.search_knowledge("security")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'security':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "fraud_protection")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("security", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with fraud protection. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_fraud_protection',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling fraud_protection query: {e}")
            return None""",
        "account_security": """def _handle_account_security(self, query: str, entities: List) -> Optional[Dict]:
        """Handle account_security queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for security information
            kb_results = self.bank_knowledge.search_knowledge("security")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'security':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "account_security")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("security", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with account security. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_account_security',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling account_security query: {e}")
            return None""",
        "compliance_inquiry": """def _handle_compliance_inquiry(self, query: str, entities: List) -> Optional[Dict]:
        """Handle compliance_inquiry queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for compliance information
            kb_results = self.bank_knowledge.search_knowledge("compliance")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'compliance':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "compliance_inquiry")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("compliance", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with compliance inquiry. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_compliance_inquiry',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling compliance_inquiry query: {e}")
            return None""",
        "regulatory_information": """def _handle_regulatory_information(self, query: str, entities: List) -> Optional[Dict]:
        """Handle regulatory_information queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for compliance information
            kb_results = self.bank_knowledge.search_knowledge("compliance")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'compliance':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "regulatory_information")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("compliance", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with regulatory information. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_regulatory_information',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling regulatory_information query: {e}")
            return None""",
        "customer_support": """def _handle_customer_support(self, query: str, entities: List) -> Optional[Dict]:
        """Handle customer_support queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for support information
            kb_results = self.bank_knowledge.search_knowledge("support")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'support':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "customer_support")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("support", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I'm here to provide customer support! I can help resolve issues and connect you with the right resources.")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_customer_support',
                'suggestions': ['How do I file a complaint?', 'What are your contact hours?', 'Can I speak to a manager?']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling customer_support query: {e}")
            return None""",
        "help_services": """def _handle_help_services(self, query: str, entities: List) -> Optional[Dict]:
        """Handle help_services queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for support information
            kb_results = self.bank_knowledge.search_knowledge("support")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'support':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "help_services")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("support", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with help services. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_help_services',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling help_services query: {e}")
            return None""",
        "complaint_services": """def _handle_complaint_services(self, query: str, entities: List) -> Optional[Dict]:
        """Handle complaint_services queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for support information
            kb_results = self.bank_knowledge.search_knowledge("support")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'support':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "complaint_services")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("support", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with complaint services. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_complaint_services',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling complaint_services query: {e}")
            return None""",
        "current_promotions": """def _handle_current_promotions(self, query: str, entities: List) -> Optional[Dict]:
        """Handle current_promotions queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for promotions information
            kb_results = self.bank_knowledge.search_knowledge("promotions")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'promotions':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "current_promotions")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("promotions", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with current promotions. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_current_promotions',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling current_promotions query: {e}")
            return None""",
        "offers_inquiry": """def _handle_offers_inquiry(self, query: str, entities: List) -> Optional[Dict]:
        """Handle offers_inquiry queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for promotions information
            kb_results = self.bank_knowledge.search_knowledge("promotions")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'promotions':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "offers_inquiry")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("promotions", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with offers inquiry. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_offers_inquiry',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling offers_inquiry query: {e}")
            return None""",
        "special_deals": """def _handle_special_deals(self, query: str, entities: List) -> Optional[Dict]:
        """Handle special_deals queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for promotions information
            kb_results = self.bank_knowledge.search_knowledge("promotions")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'promotions':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "special_deals")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("promotions", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with special deals. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_special_deals',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling special_deals query: {e}")
            return None""",
        "faq_inquiry": """def _handle_faq_inquiry(self, query: str, entities: List) -> Optional[Dict]:
        """Handle faq_inquiry queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for faqs information
            kb_results = self.bank_knowledge.search_knowledge("faqs")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'faqs':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "faq_inquiry")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("faqs", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with faq inquiry. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_faq_inquiry',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling faq_inquiry query: {e}")
            return None""",
        "common_questions": """def _handle_common_questions(self, query: str, entities: List) -> Optional[Dict]:
        """Handle common_questions queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for faqs information
            kb_results = self.bank_knowledge.search_knowledge("faqs")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == 'faqs':
                        content = result.get('content', {})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "common_questions")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("faqs", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {snippet}")
            
            # Base response template
            if not response_parts:
                response_parts.append("I can help you with common questions. What specific information would you like to know?")
            
            # Add contact information
            response_parts.append("\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\n".join(response_parts)
            
            return {
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_common_questions',
                'suggestions': ['Tell me more', 'Contact customer service', 'Find nearest branch']
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling common_questions query: {e}")
            return None""",
    }
    return handlers

# =============================================================================
# INTEGRATION INSTRUCTIONS
# =============================================================================

"""
TO INTEGRATE THESE INTENTS AND HANDLERS:

1. Add patterns to NLPService:
   - Copy patterns from NEW_INTENT_PATTERNS
   - Add to self.intent_patterns in nlp_service.py

2. Add handlers to ChatbotService:
   - Copy handler methods to chatbot_service.py
   - Ensure proper imports and dependencies

3. Update response templates:
   - Use INTENT_RESPONSE_TEMPLATES for fallback responses
   - Customize as needed for your specific use case

4. Test thoroughly:
   - Verify pattern matching works correctly
   - Test handler responses are appropriate
   - Check integration with existing services

Generated intents: {len(self.intent_patterns)}
Generated handlers: {len(self.intent_handlers)}
"""

if __name__ == "__main__":
    print("Comprehensive Intent and Handler System Generated")
    print(f"Total Intents: {len(NEW_INTENT_PATTERNS)}")
    print("Ready for integration into Amantin Financial Services Chatbot")
