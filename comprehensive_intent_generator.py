#!/usr/bin/env python3
"""
Comprehensive Intent and Handler Generator
Analyzes existing bank knowledge and website data to create complete intents
"""

import sys
import os
import re
from collections import defaultdict
from typing import Dict, List, Any

# Add the project root directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.bank_knowledge_service import BankKnowledgeService
from app.services.web_scraper_service import WebScraperService
from app.services.website_config_service import WebsiteConfigService

class IntentAnalyzer:
    """Analyzes content to generate comprehensive intents and handlers"""
    
    def __init__(self):
        self.bank_knowledge = BankKnowledgeService()
        self.web_scraper = WebScraperService()
        self.config_service = WebsiteConfigService()
        self.intent_patterns = {}
        self.intent_handlers = {}
        
    def analyze_all_content(self):
        """Analyze both bank knowledge and scraped content"""
        print("=" * 80)
        print("COMPREHENSIVE INTENT AND HANDLER GENERATOR")
        print("Amantin Financial Services - Banking Chatbot Enhancement")
        print("=" * 80)
        
        # Analyze bank knowledge base
        self._analyze_bank_knowledge()
        
        # Try to analyze scraped content
        self._analyze_scraped_content()
        
        # Generate intent patterns
        self._generate_intent_patterns()
        
        # Generate handlers
        self._generate_handlers()
        
        # Save results
        self._save_results()
        
        print(f"\n" + "=" * 80)
        print("✅ ANALYSIS COMPLETE - Generated comprehensive intents and handlers")
        print("Results saved to: comprehensive_intents.py")
        print("=" * 80)
        
    def _analyze_bank_knowledge(self):
        """Analyze the comprehensive bank knowledge base"""
        print(f"\n🏦 ANALYZING BANK KNOWLEDGE BASE")
        print("-" * 50)
        
        knowledge = self.bank_knowledge.knowledge_base
        
        # Analyze each category
        for category, data in knowledge.items():
            print(f"📚 Category: {category.replace('_', ' ').title()}")
            
            if isinstance(data, dict):
                self._extract_category_intents(category, data)
                print(f"   ✅ Processed {len(data)} items")
            else:
                print(f"   ⚠️ Non-dict data type: {type(data)}")
    
    def _analyze_scraped_content(self):
        """Analyze scraped website content if available"""
        print(f"\n🌐 ANALYZING SCRAPED WEBSITE CONTENT")
        print("-" * 50)
        
        try:
            # Get content summary
            content_summary = self.web_scraper.get_cached_content_summary()
            
            if content_summary.get('total_cached_pages', 0) > 0:
                print(f"✅ Found {content_summary['total_cached_pages']} cached pages")
                print(f"📊 Total content: {content_summary['total_content_length']:,} characters")
                
                # Get all content
                all_content = self.web_scraper.get_all_cached_content()
                self._extract_web_intents(all_content)
            else:
                print("⚠️ No cached content available")
                print("💡 Tip: Use website management to scrape content first")
                
        except Exception as e:
            print(f"❌ Error analyzing scraped content: {e}")
    
    def _extract_category_intents(self, category: str, data: Dict):
        """Extract intents from a specific category"""
        category_intents = []
        
        # Map categories to intent types
        category_mappings = {
            'bank_info': ['bank_information', 'about_bank', 'company_info'],
            'products_services': ['account_services', 'loan_services', 'card_services', 'product_inquiry'],
            'policies': ['policy_inquiry', 'procedure_inquiry', 'account_opening_requirements'],
            'fees_rates': ['fees_inquiry', 'rates_inquiry', 'pricing_information'],
            'branches_atms': ['branch_locator', 'atm_locator', 'location_services', 'contact_information'],
            'digital_services': ['digital_banking', 'mobile_banking', 'online_banking', 'ussd_services'],
            'security': ['security_inquiry', 'fraud_protection', 'account_security'],
            'compliance': ['compliance_inquiry', 'regulatory_information'],
            'support': ['customer_support', 'help_services', 'complaint_services'],
            'promotions': ['current_promotions', 'offers_inquiry', 'special_deals'],
            'faqs': ['faq_inquiry', 'common_questions']
        }
        
        intents = category_mappings.get(category, [f"{category}_inquiry"])
        category_intents.extend(intents)
        
        # Store for pattern generation
        for intent in intents:
            if intent not in self.intent_patterns:
                self.intent_patterns[intent] = {
                    'category': category,
                    'data': data,
                    'patterns': [],
                    'keywords': set(),
                    'context': []
                }
    
    def _extract_web_intents(self, web_content: List[Dict]):
        """Extract intents from scraped web content"""
        web_topics = defaultdict(int)
        
        for content_item in web_content:
            title = content_item.get('title', '').lower()
            content_text = content_item.get('content', '').lower()
            
            # Identify topics from content
            topic_patterns = {
                'account': r'\b(account|accounts|savings|current|checking)\b',
                'loan': r'\b(loan|loans|credit|lending|borrow)\b',
                'card': r'\b(card|cards|debit|credit|visa|mastercard)\b',
                'digital': r'\b(mobile|online|digital|app|internet|banking)\b',
                'branch': r'\b(branch|branches|location|office|address)\b',
                'rate': r'\b(rate|rates|interest|percentage|fee|fees)\b'
            }
            
            for topic, pattern in topic_patterns.items():
                matches = len(re.findall(pattern, content_text + ' ' + title))
                if matches > 0:
                    web_topics[topic] += matches
                    
                    # Add web-specific intents
                    web_intent = f"web_{topic}_inquiry"
                    if web_intent not in self.intent_patterns:
                        self.intent_patterns[web_intent] = {
                            'category': f'web_{topic}',
                            'data': content_item,
                            'patterns': [],
                            'keywords': set(),
                            'context': [content_text[:200]]
                        }
        
        print(f"   📊 Web topics found: {dict(web_topics)}")
    
    def _generate_intent_patterns(self):
        """Generate regex patterns for each intent"""
        print(f"\n🎯 GENERATING INTENT PATTERNS")
        print("-" * 50)
        
        # Pattern templates for different intent types
        pattern_templates = {
            'account_services': [
                r'\b(account|accounts)\s*(service|services|help|support|information)\b',
                r'\b(open|opening|create|creating)\s*(account|accounts)\b',
                r'\b(manage|managing|account|accounts)\s*(management)\b',
                r'\b(account|accounts)\s*(type|types|kind|kinds|option|options)\b',
                r'\b(savings|current|checking|fixed|deposit)\s*(account|accounts)\b'
            ],
            'loan_services': [
                r'\b(loan|loans)\s*(service|services|help|support|information)\b',
                r'\b(apply|applying)\s*(for|)\s*(loan|loans)\b',
                r'\b(personal|business|home|mortgage|car|auto)\s*(loan|loans)\b',
                r'\b(borrow|borrowing|lending)\s*(money|cash|funds)\b',
                r'\b(loan|loans)\s*(rate|rates|interest|amount|limit)\b'
            ],
            'card_services': [
                r'\b(card|cards)\s*(service|services|help|support|information)\b',
                r'\b(debit|credit)\s*(card|cards)\b',
                r'\b(apply|applying)\s*(for|)\s*(card|cards)\b',
                r'\b(card|cards)\s*(fee|fees|rate|rates|limit|limits)\b',
                r'\b(visa|mastercard|atm)\s*(card|cards)\b'
            ],
            'digital_banking': [
                r'\b(mobile|online|digital|internet)\s*(banking|bank|service|services)\b',
                r'\b(mobile|banking|bank)\s*(app|application)\b',
                r'\b(online|internet)\s*(banking|bank|account|accounts)\b',
                r'\b(digital|electronic)\s*(payment|payments|transfer|transfers)\b',
                r'\b(ussd|sms)\s*(banking|bank|service|services)\b'
            ],
            'branch_locator': [
                r'\b(branch|branches)\s*(location|locations|address|addresses)\b',
                r'\b(find|locate|where)\s*(branch|branches|office|offices)\b',
                r'\b(near|nearest|close|closest)\s*(branch|branches)\b',
                r'\b(branch|branches)\s*(hour|hours|time|times)\b',
                r'\b(contact|phone|email)\s*(information|info|detail|details)\b'
            ],
            'fees_inquiry': [
                r'\b(fee|fees|charge|charges|cost|costs)\s*(information|info|inquiry|question)\b',
                r'\b(how\s*much|cost|price|pricing)\s*(fee|fees|charge|charges)\b',
                r'\b(account|transaction|service|card)\s*(fee|fees|charge|charges)\b',
                r'\b(bank|banking)\s*(fee|fees|charge|charges|cost|costs)\b'
            ],
            'rates_inquiry': [
                r'\b(rate|rates|interest)\s*(information|info|inquiry|question)\b',
                r'\b(interest|deposit|loan|saving|savings)\s*(rate|rates)\b',
                r'\b(current|latest|today)\s*(rate|rates|interest)\b',
                r'\b(what|how\s*much)\s*(rate|rates|interest)\b'
            ],
            'customer_support': [
                r'\b(help|support|assistance|customer)\s*(service|support)\b',
                r'\b(complain|complaint|complains|complaints|problem|problems)\b',
                r'\b(contact|call|phone|email|chat)\s*(support|help|service)\b',
                r'\b(issue|issues|trouble|difficulty)\s*(with|account|service)\b'
            ],
            'security_inquiry': [
                r'\b(security|secure|safety|safe|protection)\s*(account|banking|information)\b',
                r'\b(fraud|scam|phishing)\s*(protection|alert|prevention)\b',
                r'\b(password|pin|authentication)\s*(help|support|reset|change)\b',
                r'\b(account|banking)\s*(security|safety|protection)\b'
            ]
        }
        
        # Apply patterns to intents
        for intent_name, intent_data in self.intent_patterns.items():
            # Find matching template
            template_key = None
            for template_name in pattern_templates.keys():
                if template_name in intent_name or any(word in intent_name for word in template_name.split('_')):
                    template_key = template_name
                    break
            
            if template_key:
                intent_data['patterns'] = pattern_templates[template_key]
            else:
                # Generate basic patterns for unmatched intents
                base_words = intent_name.replace('_', ' ').split()
                intent_data['patterns'] = [
                    f"\\b({'|'.join(base_words)})\\b",
                    f"\\b({'|'.join(base_words)})\\s*(help|information|service|support)\\b"
                ]
            
            print(f"✅ Generated {len(intent_data['patterns'])} patterns for: {intent_name}")
        
        print(f"📊 Total intents generated: {len(self.intent_patterns)}")
    
    def _generate_handlers(self):
        """Generate handler methods for each intent"""
        print(f"\n🔧 GENERATING INTENT HANDLERS")
        print("-" * 50)
        
        for intent_name, intent_data in self.intent_patterns.items():
            handler_code = self._create_handler_method(intent_name, intent_data)
            self.intent_handlers[intent_name] = handler_code
            print(f"✅ Generated handler for: {intent_name}")
        
        print(f"📊 Total handlers generated: {len(self.intent_handlers)}")
    
    def _create_handler_method(self, intent_name: str, intent_data: Dict) -> str:
        """Create specialized handler method for an intent"""
        method_name = f"_handle_{intent_name}"
        category = intent_data['category']
        
        # Get relevant data for response
        response_template = self._get_response_template(intent_name, intent_data)
        
        return f'''
    def {method_name}(self, query: str, entities: List) -> Optional[Dict]:
        """Handle {intent_name} queries with comprehensive data integration"""
        try:
            response_parts = []
            confidence = 0.85
            
            # Search knowledge base for {category} information
            kb_results = self.bank_knowledge.search_knowledge("{category.replace('_', ' ')}")
            if kb_results:
                # Process knowledge base results
                for result in kb_results[:2]:
                    if result.get('category') == '{category}':
                        content = result.get('content', {{}})
                        if isinstance(content, dict):
                            # Extract relevant information based on intent
                            relevant_info = self._extract_relevant_info(content, "{intent_name}")
                            if relevant_info:
                                response_parts.append(relevant_info)
            
            # Search web scraped content for current information
            web_results = self.web_scraper.search_scraped_content("{category.replace('_', ' ')}", limit=2)
            if web_results and web_results[0]['relevance'] > 0.4:
                response_parts.append("📋 **Latest Information:**")
                for result in web_results[:2]:
                    snippet = result['snippet'][:150] + "..." if len(result['snippet']) > 150 else result['snippet']
                    response_parts.append(f"• {{snippet}}")
            
            # Base response template
            if not response_parts:
                response_parts.append("{response_template}")
            
            # Add contact information
            response_parts.append("\\n📞 **Need assistance?** Call 0302-123-456 or visit any branch")
            
            final_response = "\\n".join(response_parts)
            
            return {{
                'content': final_response,
                'confidence': confidence,
                'category': 'comprehensive_{intent_name}',
                'suggestions': {self._get_suggestions(intent_name)}
            }}
            
        except Exception as e:
            current_app.logger.error(f"Error handling {intent_name} query: {{e}}")
            return None
'''
    
    def _get_response_template(self, intent_name: str, intent_data: Dict) -> str:
        """Get response template for intent"""
        templates = {
            'account_services': "I can help you with account services! We offer savings accounts, current accounts, and fixed deposits with competitive rates and great features.",
            'loan_services': "I'm here to assist with loan services! We provide personal loans, business loans, mortgages, and asset financing with flexible terms.",
            'card_services': "I can help with card services! We offer debit and credit cards with various benefits and convenient payment options.",
            'digital_banking': "I can guide you through our digital banking services! Our mobile app and online banking provide 24/7 access to your accounts.",
            'branch_locator': "I can help you find our branch locations! We have convenient branches and ATMs across Ghana to serve you better.",
            'fees_inquiry': "I can provide information about our fees and charges! We maintain transparent pricing for all our services.",
            'rates_inquiry': "I can share our current interest rates! We offer competitive rates for deposits and loans.",
            'customer_support': "I'm here to provide customer support! I can help resolve issues and connect you with the right resources.",
            'security_inquiry': "I can help with security and account protection! We have robust measures to keep your banking safe and secure."
        }
        
        # Find matching template
        for template_key, template_text in templates.items():
            if template_key in intent_name:
                return template_text
        
        # Default template
        return f"I can help you with {intent_name.replace('_', ' ')}. What specific information would you like to know?"
    
    def _get_suggestions(self, intent_name: str) -> List[str]:
        """Get follow-up suggestions for intent"""
        suggestions_map = {
            'account_services': ["What types of accounts do you offer?", "How do I open an account?", "What are the account fees?"],
            'loan_services': ["What loan types are available?", "How do I apply for a loan?", "What are the interest rates?"],
            'card_services': ["What cards do you offer?", "How do I apply for a card?", "What are the card benefits?"],
            'digital_banking': ["How do I download the app?", "What can I do online?", "Is mobile banking secure?"],
            'branch_locator': ["Where is the nearest branch?", "What are the branch hours?", "Do you have weekend service?"],
            'fees_inquiry': ["What are account fees?", "Are there transaction charges?", "How can I avoid fees?"],
            'rates_inquiry': ["What are current deposit rates?", "What are loan interest rates?", "Do rates change often?"],
            'customer_support': ["How do I file a complaint?", "What are your contact hours?", "Can I speak to a manager?"],
            'security_inquiry': ["How do you protect accounts?", "What if I suspect fraud?", "How do I change my PIN?"]
        }
        
        # Find matching suggestions
        for key, suggestions in suggestions_map.items():
            if key in intent_name:
                return suggestions
        
        # Default suggestions
        return ["Tell me more", "Contact customer service", "Find nearest branch"]
    
    def _save_results(self):
        """Save generated intents and handlers to file"""
        content = f'''#!/usr/bin/env python3
"""
Comprehensive Intents and Handlers for Amantin Financial Services Chatbot
Auto-generated from bank knowledge base and website content analysis
Generated on: {os.popen('date /t & time /t').read().strip()}
"""

from typing import Dict, List, Optional
from flask import current_app

# =============================================================================
# INTENT PATTERNS FOR NLP SERVICE
# =============================================================================

NEW_INTENT_PATTERNS = {{
'''
        
        # Add intent patterns
        for intent_name, intent_data in self.intent_patterns.items():
            content += f"    '{intent_name}': [\n"
            for pattern in intent_data['patterns']:
                content += f"        r'{pattern}',\n"
            content += f"    ],\n"
        
        content += '''
}

# =============================================================================
# INTENT RESPONSE TEMPLATES
# =============================================================================

INTENT_RESPONSE_TEMPLATES = {
'''
        
        # Add response templates
        for intent_name, intent_data in self.intent_patterns.items():
            template = self._get_response_template(intent_name, intent_data)
            content += f'    "{intent_name}": """{template}""",\n'
        
        content += '''
}

# =============================================================================
# HANDLER METHODS FOR CHATBOT SERVICE
# =============================================================================

def get_comprehensive_handlers():
    """Returns all comprehensive handler methods as strings"""
    handlers = {
'''
        
        # Add handler methods
        for intent_name, handler_code in self.intent_handlers.items():
            content += f'        "{intent_name}": """{handler_code.strip()}""",\n'
        
        content += '''    }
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
'''
        
        # Write to file
        with open('comprehensive_intents.py', 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"💾 Saved comprehensive intents and handlers to: comprehensive_intents.py")

def main():
    """Main function to run the analysis"""
    analyzer = IntentAnalyzer()
    analyzer.analyze_all_content()

if __name__ == "__main__":
    main()
