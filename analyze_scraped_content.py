#!/usr/bin/env python3
"""
Scan all scraped website data to identify key topics and create comprehensive intents
"""

import sys
import os
import re
from collections import defaultdict, Counter

# Add the project root directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.web_scraper_service import WebScraperService
from app.services.website_config_service import WebsiteConfigService

def analyze_scraped_content():
    """Analyze all scraped content to identify key topics for intents"""
    print("=" * 70)
    print("ANALYZING SCRAPED CONTENT FOR INTENT CREATION")
    print("=" * 70)
    
    try:
        # Initialize services
        web_scraper = WebScraperService()
        config_service = WebsiteConfigService()
        
        # Get scraped content summary
        content_summary = web_scraper.get_cached_content_summary()
        
        if not content_summary.get('has_cached_content', False):
            print("❌ No cached content found. Running web scraping...")
            
            # Try to scrape fresh content
            scraping_result = web_scraper.scrape_bank_website(max_pages=10)
            
            if not scraping_result.get('success', False):
                print("❌ Scraping failed. Cannot analyze content.")
                return
            
            content_summary = web_scraper.get_cached_content_summary()
        
        print(f"📊 Content Summary:")
        print(f"   Pages scraped: {content_summary.get('pages_count', 0)}")
        print(f"   Total characters: {content_summary.get('total_characters', 0):,}")
        print(f"   Last updated: {content_summary.get('last_updated', 'Unknown')}")
        
        # Get all cached content
        all_content = web_scraper.get_all_cached_content()
        
        # Analyze content for key topics
        print(f"\n🔍 ANALYZING {len(all_content)} PAGES FOR KEY TOPICS:")
        
        # Topic extraction patterns
        topic_patterns = {
            'accounts': {
                'patterns': [
                    r'\b(account|accounts)\b',
                    r'\b(savings|current|susu|salary)\s*(account|accounts)\b',
                    r'\b(checking|fixed|deposit)\s*(account|accounts)\b'
                ],
                'keywords': set()
            },
            'loans': {
                'patterns': [
                    r'\b(loan|loans|lending|credit)\b',
                    r'\b(mortgage|personal|business|auto|car)\s*(loan|loans)\b',
                    r'\b(borrow|borrowing|financing)\b'
                ],
                'keywords': set()
            },
            'cards': {
                'patterns': [
                    r'\b(card|cards|debit|credit)\b',
                    r'\b(visa|mastercard|atm)\b',
                    r'\b(payment|transactions)\s*(card|cards)\b'
                ],
                'keywords': set()
            },
            'digital_services': {
                'patterns': [
                    r'\b(mobile|online|internet|digital)\s*(banking|bank|service|services)\b',
                    r'\b(app|application|ussd|sms)\b',
                    r'\b(transfer|payment|bill)\s*(online|mobile|digital)\b'
                ],
                'keywords': set()
            },
            'branches_atms': {
                'patterns': [
                    r'\b(branch|branches|location|locations)\b',
                    r'\b(atm|atms|cash|machine|machines)\b',
                    r'\b(address|contact|phone|email)\b'
                ],
                'keywords': set()
            },
            'rates_fees': {
                'patterns': [
                    r'\b(rate|rates|interest|percentage)\b',
                    r'\b(fee|fees|charge|charges|cost|costs)\b',
                    r'\b(price|pricing|tariff|tariffs)\b'
                ],
                'keywords': set()
            },
            'insurance': {
                'patterns': [
                    r'\b(insurance|insure|policy|policies)\b',
                    r'\b(life|health|auto|car|home)\s*(insurance|policy)\b',
                    r'\b(coverage|premium|claim|claims)\b'
                ],
                'keywords': set()
            },
            'investment': {
                'patterns': [
                    r'\b(investment|investments|invest|investing)\b',
                    r'\b(portfolio|fund|funds|stocks|bonds)\b',
                    r'\b(mutual|pension|retirement)\b'
                ],
                'keywords': set()
            },
            'support': {
                'patterns': [
                    r'\b(help|support|customer|service)\b',
                    r'\b(complaint|complain|problem|issue)\b',
                    r'\b(contact|call|phone|email|chat)\b'
                ],
                'keywords': set()
            },
            'security': {
                'patterns': [
                    r'\b(security|secure|fraud|scam)\b',
                    r'\b(pin|password|authentication|verify)\b',
                    r'\b(safety|protection|alert|alerts)\b'
                ],
                'keywords': set()
            }
        }
        
        # Analyze each page
        page_topics = defaultdict(int)
        topic_contexts = defaultdict(list)
        all_sentences = []
        
        for content_item in all_content:
            url = content_item.get('url', '')
            title = content_item.get('title', '')
            content_text = content_item.get('content', '').lower()
            
            print(f"\n📄 Analyzing: {title}")
            print(f"   URL: {url}")
            
            # Extract sentences for context
            sentences = re.split(r'[.!?]+', content_text)
            sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
            all_sentences.extend(sentences)
            
            # Count topic occurrences
            for topic, config in topic_patterns.items():
                topic_count = 0
                topic_keywords = set()
                
                for pattern in config['patterns']:
                    matches = re.findall(pattern, content_text, re.IGNORECASE)
                    topic_count += len(matches)
                    topic_keywords.update([m if isinstance(m, str) else ' '.join(m) for m in matches])
                
                if topic_count > 0:
                    page_topics[topic] += topic_count
                    config['keywords'].update(topic_keywords)
                    
                    # Get context sentences for this topic
                    for sentence in sentences[:20]:  # Limit to first 20 sentences
                        for pattern in config['patterns']:
                            if re.search(pattern, sentence, re.IGNORECASE):
                                topic_contexts[topic].append({
                                    'sentence': sentence[:200],
                                    'url': url,
                                    'title': title
                                })
                                break
                
                print(f"   {topic}: {topic_count} mentions")
        
        # Display results
        print(f"\n📊 TOPIC ANALYSIS RESULTS:")
        print("-" * 50)
        
        sorted_topics = sorted(page_topics.items(), key=lambda x: x[1], reverse=True)
        
        for topic, count in sorted_topics:
            print(f"\n🏷️ {topic.upper().replace('_', ' ')}: {count} mentions")
            
            # Show keywords found
            keywords = list(topic_patterns[topic]['keywords'])[:10]
            if keywords:
                print(f"   Keywords: {', '.join(keywords)}")
            
            # Show sample contexts
            contexts = topic_contexts[topic][:3]
            if contexts:
                print(f"   Sample contexts:")
                for i, ctx in enumerate(contexts, 1):
                    print(f"     {i}. {ctx['sentence'][:150]}...")
        
        # Generate intent patterns
        print(f"\n🎯 GENERATING INTENT PATTERNS:")
        print("=" * 50)
        
        intent_suggestions = generate_intent_patterns(topic_patterns, topic_contexts)
        
        for intent_name, intent_data in intent_suggestions.items():
            print(f"\n💡 Intent: {intent_name}")
            print(f"   Patterns: {intent_data['patterns']}")
            print(f"   Keywords: {intent_data['keywords'][:5]}")
            if intent_data.get('context'):
                print(f"   Context: {intent_data['context'][:100]}...")
        
        # Save analysis to file
        save_analysis_results(intent_suggestions, topic_contexts)
        
        print(f"\n" + "=" * 70)
        print("✅ ANALYSIS COMPLETE")
        print("Results saved to intent_analysis.py")
        print("=" * 70)
        
    except Exception as e:
        print(f"❌ Error during analysis: {e}")
        import traceback
        traceback.print_exc()

def generate_intent_patterns(topic_patterns, topic_contexts):
    """Generate intent patterns based on analyzed topics"""
    intent_suggestions = {}
    
    # Map topics to intents
    topic_intent_mapping = {
        'accounts': {
            'intent_name': 'account_services',
            'base_patterns': [
                r'account.*service|service.*account',
                r'manage.*account|account.*management',
                r'account.*type|type.*account',
                r'account.*feature|feature.*account'
            ]
        },
        'loans': {
            'intent_name': 'loan_services',
            'base_patterns': [
                r'loan.*service|service.*loan',
                r'apply.*loan|loan.*application',
                r'loan.*rate|rate.*loan',
                r'borrow.*money|money.*borrow'
            ]
        },
        'cards': {
            'intent_name': 'card_services',
            'base_patterns': [
                r'card.*service|service.*card',
                r'debit.*card|credit.*card',
                r'card.*application|apply.*card',
                r'card.*fee|fee.*card'
            ]
        },
        'digital_services': {
            'intent_name': 'digital_banking',
            'base_patterns': [
                r'mobile.*banking|online.*banking',
                r'digital.*service|digital.*banking',
                r'app.*bank|bank.*app',
                r'internet.*banking|web.*banking'
            ]
        },
        'branches_atms': {
            'intent_name': 'location_services',
            'base_patterns': [
                r'branch.*location|location.*branch',
                r'find.*branch|branch.*near',
                r'atm.*location|location.*atm',
                r'contact.*info|bank.*address'
            ]
        },
        'rates_fees': {
            'intent_name': 'rates_and_fees',
            'base_patterns': [
                r'interest.*rate|rate.*interest',
                r'bank.*fee|fee.*bank',
                r'charge.*account|account.*charge',
                r'cost.*service|service.*cost'
            ]
        },
        'insurance': {
            'intent_name': 'insurance_services',
            'base_patterns': [
                r'insurance.*service|service.*insurance',
                r'insurance.*policy|policy.*insurance',
                r'insurance.*coverage|coverage.*insurance',
                r'insurance.*claim|claim.*insurance'
            ]
        },
        'investment': {
            'intent_name': 'investment_services',
            'base_patterns': [
                r'investment.*service|service.*investment',
                r'portfolio.*management|manage.*portfolio',
                r'mutual.*fund|fund.*investment',
                r'retirement.*plan|pension.*plan'
            ]
        },
        'support': {
            'intent_name': 'customer_support',
            'base_patterns': [
                r'customer.*support|support.*customer',
                r'help.*service|service.*help',
                r'complaint.*service|service.*complaint',
                r'contact.*support|support.*contact'
            ]
        },
        'security': {
            'intent_name': 'security_services',
            'base_patterns': [
                r'security.*service|service.*security',
                r'fraud.*protection|protection.*fraud',
                r'account.*security|security.*account',
                r'password.*help|help.*password'
            ]
        }
    }
    
    # Generate patterns for each intent
    for topic, mapping in topic_intent_mapping.items():
        intent_name = mapping['intent_name']
        base_patterns = mapping['base_patterns']
        
        # Get keywords from topic analysis
        topic_keywords = list(topic_patterns[topic]['keywords'])[:10]
        
        # Get sample context
        contexts = topic_contexts.get(topic, [])
        sample_context = contexts[0]['sentence'] if contexts else ""
        
        intent_suggestions[intent_name] = {
            'patterns': base_patterns,
            'keywords': topic_keywords,
            'context': sample_context,
            'topic_source': topic
        }
    
    return intent_suggestions

def save_analysis_results(intent_suggestions, topic_contexts):
    """Save analysis results to a Python file for easy integration"""
    
    content = '''#!/usr/bin/env python3
"""
Auto-generated intent patterns and handlers based on scraped website analysis
Generated on: ''' + str(os.popen('date').read().strip()) + '''
"""

# New intent patterns to add to NLPService
NEW_INTENT_PATTERNS = {
'''
    
    # Add intent patterns
    for intent_name, intent_data in intent_suggestions.items():
        content += f"    '{intent_name}': [\n"
        for pattern in intent_data['patterns']:
            content += f"        r'{pattern}',\n"
        content += f"    ],\n"
    
    content += '''}

# Intent response templates for ChatbotService
INTENT_RESPONSES = {
'''
    
    # Add response templates
    for intent_name, intent_data in intent_suggestions.items():
        topic = intent_data['topic_source']
        response = generate_response_template(intent_name, topic, intent_data)
        content += f"    '{intent_name}': \"\"\"{response}\"\"\",\n"
    
    content += '''}

# Handler methods for specialized processing
def get_intent_handler_code():
    """Returns code for specialized intent handlers"""
    return """
    # Add these methods to ChatbotService class
    
'''
    
    # Add handler methods
    for intent_name, intent_data in intent_suggestions.items():
        handler_code = generate_handler_method(intent_name, intent_data)
        content += handler_code
    
    content += '''"""
    
if __name__ == "__main__":
    print("Intent patterns and handlers generated from scraped content analysis")
    print(f"New intents: {list(NEW_INTENT_PATTERNS.keys())}")
'''
    
    # Write to file
    with open('intent_analysis.py', 'w', encoding='utf-8') as f:
        f.write(content)

def generate_response_template(intent_name, topic, intent_data):
    """Generate response template based on intent and topic"""
    
    templates = {
        'account_services': "I can help you with account services! We offer various account types including savings, current, and specialized accounts. Would you like information about opening a new account, managing your existing account, or learning about account features and benefits?",
        
        'loan_services': "I'm here to help with loan services! We provide personal loans, business loans, mortgages, and more. Are you interested in applying for a loan, checking loan rates, understanding loan requirements, or managing an existing loan?",
        
        'card_services': "I can assist you with card services! We offer debit cards, credit cards, and payment solutions. Would you like to apply for a card, learn about card features and fees, report a card issue, or manage your existing cards?",
        
        'digital_banking': "I can help you with digital banking services! Our mobile app and online banking platform offer convenient 24/7 access to your accounts. Are you interested in mobile banking features, online services, digital payments, or troubleshooting digital banking issues?",
        
        'location_services': "I can help you find our locations! We have branches and ATMs conveniently located to serve you. Would you like to find the nearest branch, locate ATMs, get contact information, or learn about branch hours and services?",
        
        'rates_and_fees': "I can provide information about our rates and fees! We offer competitive interest rates and transparent fee structures. Are you looking for savings rates, loan rates, account fees, or service charges?",
        
        'insurance_services': "I can help with insurance services! We offer various insurance products to protect you and your assets. Are you interested in life insurance, health insurance, auto insurance, or learning about coverage options?",
        
        'investment_services': "I can assist with investment services! We provide investment solutions to help you grow your wealth. Would you like information about mutual funds, portfolio management, retirement planning, or investment advice?",
        
        'customer_support': "I'm here to provide customer support! I can help resolve issues, answer questions, and guide you to the right resources. What specific assistance do you need today?",
        
        'security_services': "I can help with security and fraud protection! We take your account security seriously and offer various protection services. Are you concerned about fraud, need help with passwords, want to report suspicious activity, or learn about security features?"
    }
    
    return templates.get(intent_name, f"I can help you with {intent_name.replace('_', ' ')}. What specific information or assistance do you need?")

def generate_handler_method(intent_name, intent_data):
    """Generate handler method code for the intent"""
    
    method_name = f"_handle_{intent_name}"
    
    return f'''
    def {method_name}(self, query: str, entities: List) -> Optional[Dict]:
        """Handle {intent_name} queries with scraped data integration"""
        try:
            # Search web scraped content for {intent_name} information
            web_results = self.web_scraper.search_scraped_content("{intent_data['topic_source']}", limit=3)
            
            # Search knowledge base for {intent_name} information
            kb_results = self.bank_knowledge.search_knowledge("{intent_data['topic_source']}")
            
            # Build response combining web and knowledge base data
            response_parts = []
            
            if web_results:
                response_parts.append("📋 **Latest Information from our website:**")
                for result in web_results:
                    if result['relevance'] > 0.5:
                        snippet = result['snippet'][:200] + "..." if len(result['snippet']) > 200 else result['snippet']
                        response_parts.append(f"• {{snippet}}")
            
            if kb_results:
                response_parts.append("\\n💼 **Service Details:**")
                # Add relevant knowledge base information
                for kb_item in kb_results[:2]:
                    if kb_item.get('category') in ['{intent_data['topic_source']}', 'products_services']:
                        content = kb_item.get('content', {{}})
                        # Process content based on intent type
                        response_parts.append(f"• Comprehensive {intent_data['topic_source']} services available")
            
            if response_parts:
                final_response = "\\n".join(response_parts)
                final_response += "\\n\\n📞 **Need more help?** Call us at 0302-123-456 or visit any branch!"
                
                return {{
                    'content': final_response,
                    'confidence': 0.90,
                    'category': 'synchronized_{intent_name}',
                    'suggestions': [
                        f"Tell me more about {{intent_data['keywords'][0] if intent_data['keywords'] else intent_name}}",
                        "Contact customer service",
                        "Find nearest branch"
                    ]
                }}
            
            return None
            
        except Exception as e:
            current_app.logger.error(f"Error handling {intent_name} query: {{e}}")
            return None
'''

if __name__ == "__main__":
    analyze_scraped_content()
