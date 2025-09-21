"""
Core chatbot service that addresses modern communication gaps
Implements intelligent conversation flow and context management
"""

import time
from datetime import datetime
from typing import Dict, List, Optional
from flask import current_app
from app.services.database_service import DatabaseService
from app.services.nlp_service import NLPService
from app.services.bank_knowledge_service import BankKnowledgeService
from app.services.web_scraper_service import WebScraperService
import time
import logging
import uuid
from datetime import datetime, timedelta
# Temporarily commented out: from app.services.database_service import DatabaseService

class ChatbotService:
    """
    Main chatbot service that handles conversation flow and addresses
    modern communication gaps in customer service
    """
    
    def __init__(self):
        self.nlp_service = NLPService()
        self.bank_knowledge = BankKnowledgeService()  # Add comprehensive bank knowledge
        self.web_scraper = WebScraperService()  # Add web scraping capability
        # Use app's database service when available
        
        # Voice integration flag
        self.voice_enabled = True
        self.conversation_context = {}
        self.escalation_triggers = {
            'frustration_keywords': ['angry', 'frustrated', 'terrible', 'horrible', 'useless', 'hate'],
            'repeat_threshold': 3,  # Number of similar questions before escalation
            'confusion_threshold': 2,  # Number of "I don't understand" responses
            'time_threshold': 1800  # 30 minutes without resolution
        }
        # Initialize OpenAI service for enhanced response generation
        self.openai_service = None
        self.hybrid_manager = None
        self._initialize_openai_service()
    
    def _initialize_openai_service(self):
        """Initialize OpenAI service for enhanced response generation"""
        try:
            from app.services.openai_service import OpenAIService
            from app.services.hybrid_manager import HybridProcessingManager
            
            self.openai_service = OpenAIService()
            self.hybrid_manager = HybridProcessingManager()
            
            if self.openai_service.is_enabled():
                print("ChatbotService: OpenAI integration enabled")
            else:
                print("ChatbotService: OpenAI available but not enabled")
        except Exception as e:
            print(f"ChatbotService: OpenAI integration failed: {e}")
            self.openai_service = None
            self.hybrid_manager = None
    
    @property
    def db_service(self):
        """Get database service from current app"""
        return current_app.db_service
        
    def process_user_message(self, user_input: str, user_id: str, conversation_id: str, session_id: str = None) -> Dict:
        """
        Process user message and generate appropriate response
        Addresses communication gaps through intelligent analysis
        """
        start_time = time.time()
        
        try:
            # Get or create conversation
            conversation = self._get_or_create_conversation(user_id, conversation_id, session_id)
            if not conversation:
                return self._create_error_response("Failed to initialize conversation")
            
            # Analyze user input for communication patterns
            analysis = self.nlp_service.analyze_message(user_input)
            
            # Update conversation context
            self._update_conversation_context(conversation['id'], analysis)
            
            # Save user message
            user_message_data = {
                'conversation_id': conversation['id'],
                'content': user_input,
                'message_type': 'user',
                'intent': analysis.get('intent'),
                'entities': analysis.get('entities'),
                'sentiment': analysis.get('sentiment'),
                'sentiment_score': analysis.get('sentiment_score'),
                'language': analysis.get('language', 'en')
            }
            
            saved_message = self.db_service.save_message(user_message_data)
            if not saved_message:
                current_app.logger.error("Failed to save user message")
            
            # Check for escalation triggers
            escalation_needed = self._check_escalation_triggers(conversation['id'], analysis)
            
            if escalation_needed:
                response = self._handle_escalation(conversation['id'], user_id, analysis)
            else:
                # Generate bot response
                response = self._generate_bot_response(user_input, analysis, conversation['id'])
            
            # Save bot response
            response_time = time.time() - start_time
            bot_message_data = {
                'conversation_id': conversation['id'],
                'content': response['message'],
                'message_type': 'bot',
                'response_source': response.get('source', 'ai_model'),
                'response_time': response_time,
                'confidence_score': response.get('confidence', 0.8)
            }
            
            saved_bot_message = self.db_service.save_message(bot_message_data)
            
            # Update conversation metrics
            self._update_conversation_metrics(conversation['id'], analysis, response)
            
            return {
                'success': True,
                'message': response['message'],
                'conversation_id': conversation['id'],
                'intent': analysis.get('intent'),
                'sentiment': analysis.get('sentiment'),
                'confidence': response.get('confidence', 0.8),
                'source': response.get('source', 'ai_model'),
                'escalated': escalation_needed,
                'suggestions': response.get('suggestions', []),
                'quick_replies': response.get('quick_replies', []),
                'response_time': round(response_time, 3)
            }
            
        except Exception as e:
            current_app.logger.error(f"Error processing user message: {e}")
            return self._create_error_response("I'm sorry, I encountered an error. Please try again.")
    
    def _get_or_create_conversation(self, user_id: str, conversation_id: str, session_id: str = None) -> Optional[Dict]:
        """Get existing conversation or create new one"""
        try:
            current_app.logger.info(f"ChatbotService: Getting/creating conversation for user_id={user_id}, conversation_id={conversation_id}, session_id={session_id}")
            
            # Use the app's database service
            db_service = current_app.db_service
            current_app.logger.info(f"ChatbotService: Database service available: {db_service is not None}")
            
            if conversation_id:
                current_app.logger.info(f"ChatbotService: Using existing conversation_id: {conversation_id}")
                # For now, we'll assume if conversation_id is provided, it exists
                # SimpleDatabaseService doesn't have get_conversation method
                return {'id': conversation_id, 'user_id': user_id, 'session_id': session_id}
            
            # Create new conversation
            current_app.logger.info(f"ChatbotService: Creating new conversation")
            result = db_service.create_conversation(user_id, session_id)
            current_app.logger.info(f"ChatbotService: Conversation creation result: {result}")
            return result
            
        except Exception as e:
            current_app.logger.error(f"Error getting/creating conversation: {e}")
            current_app.logger.exception("Full traceback:")
            return None
    
    def _update_conversation_context(self, conversation_id: str, analysis: Dict):
        """Update conversation context for better communication"""
        try:
            if conversation_id not in self.conversation_context:
                self.conversation_context[conversation_id] = {
                    'message_count': 0,
                    'intents': [],
                    'entities': {},
                    'sentiment_history': [],
                    'topics': [],
                    'user_preferences': {},
                    'communication_issues': [],
                    'last_activity': datetime.utcnow()
                }
            
            context = self.conversation_context[conversation_id]
            context['message_count'] += 1
            context['last_activity'] = datetime.utcnow()
            
            # Track intents
            if analysis.get('intent'):
                context['intents'].append(analysis['intent'])
                # Keep only last 10 intents
                context['intents'] = context['intents'][-10:]
            
            # Track entities
            if analysis.get('entities'):
                for entity in analysis['entities']:
                    entity_type = entity.get('type')
                    entity_value = entity.get('value')
                    if entity_type and entity_value:
                        if entity_type not in context['entities']:
                            context['entities'][entity_type] = []
                        if entity_value not in context['entities'][entity_type]:
                            context['entities'][entity_type].append(entity_value)
            
            # Track sentiment
            if analysis.get('sentiment'):
                context['sentiment_history'].append({
                    'sentiment': analysis['sentiment'],
                    'score': analysis.get('sentiment_score', 0),
                    'timestamp': datetime.utcnow().isoformat()
                })
                # Keep only last 5 sentiment entries
                context['sentiment_history'] = context['sentiment_history'][-5:]
            
            # Detect communication issues
            self._detect_communication_issues(context, analysis)
            
        except Exception as e:
            current_app.logger.error(f"Error updating conversation context: {e}")
    
    def _detect_communication_issues(self, context: Dict, analysis: Dict):
        """Detect potential communication gaps"""
        try:
            issues = []
            
            # Check for repeated intents (user not getting help)
            if len(context['intents']) >= 3:
                recent_intents = context['intents'][-3:]
                if len(set(recent_intents)) == 1:
                    issues.append({
                        'type': 'repeated_intent',
                        'description': 'User asking same type of question repeatedly',
                        'severity': 'medium'
                    })
            
            # Check for negative sentiment trend
            if len(context['sentiment_history']) >= 3:
                recent_sentiments = [s['score'] for s in context['sentiment_history'][-3:]]
                if all(score < 0 for score in recent_sentiments):
                    issues.append({
                        'type': 'negative_sentiment_trend',
                        'description': 'User sentiment getting increasingly negative',
                        'severity': 'high'
                    })
            
            # Check for confusion indicators
            user_message = analysis.get('original_text', '').lower()
            confusion_words = ['confused', 'dont understand', "don't understand", 'what do you mean', 'unclear']
            if any(word in user_message for word in confusion_words):
                issues.append({
                    'type': 'user_confusion',
                    'description': 'User expressing confusion or lack of understanding',
                    'severity': 'medium'
                })
            
            # Check for urgency without resolution
            urgency_words = ['urgent', 'asap', 'immediately', 'emergency', 'critical']
            if any(word in user_message for word in urgency_words) and context['message_count'] > 5:
                issues.append({
                    'type': 'urgent_unresolved',
                    'description': 'Urgent issue not resolved after multiple exchanges',
                    'severity': 'high'
                })
            
            # Add new issues to context
            context['communication_issues'].extend(issues)
            # Keep only recent issues
            context['communication_issues'] = context['communication_issues'][-10:]
            
        except Exception as e:
            current_app.logger.error(f"Error detecting communication issues: {e}")
    
    def _check_escalation_triggers(self, conversation_id: str, analysis: Dict) -> bool:
        """Check if conversation should be escalated to human agent"""
        try:
            context = self.conversation_context.get(conversation_id, {})
            
            # Check for frustration keywords
            user_message = analysis.get('original_text', '').lower()
            frustration_count = sum(1 for word in self.escalation_triggers['frustration_keywords'] 
                                  if word in user_message)
            
            if frustration_count >= 2:
                return True
            
            # Check for repeated similar questions
            if len(context.get('intents', [])) >= self.escalation_triggers['repeat_threshold']:
                recent_intents = context['intents'][-self.escalation_triggers['repeat_threshold']:]
                if len(set(recent_intents)) <= 1:
                    return True
            
            # Check for prolonged negative sentiment
            sentiment_history = context.get('sentiment_history', [])
            if len(sentiment_history) >= 3:
                negative_count = sum(1 for s in sentiment_history[-3:] if s['score'] < -0.3)
                if negative_count >= 3:
                    return True
            
            # Check for high severity communication issues
            issues = context.get('communication_issues', [])
            high_severity_issues = [i for i in issues if i.get('severity') == 'high']
            if len(high_severity_issues) >= 2:
                return True
            
            # Check conversation duration
            if context.get('last_activity'):
                conversation_duration = datetime.utcnow() - context['last_activity']
                if conversation_duration.total_seconds() > self.escalation_triggers['time_threshold']:
                    if context.get('message_count', 0) > 10:  # Long conversation without resolution
                        return True
            
            return False
            
        except Exception as e:
            current_app.logger.error(f"Error checking escalation triggers: {e}")
            return False
    
    def _handle_escalation(self, conversation_id: str, user_id: str, analysis: Dict) -> Dict:
        """Handle conversation escalation to human agent"""
        try:
            # Update conversation status
            self.db_service.update_conversation_status(conversation_id, 'escalated')
            
            # Create support ticket
            context = self.conversation_context.get(conversation_id, {})
            ticket_data = {
                'user_id': user_id,
                'conversation_id': conversation_id,
                'subject': 'Escalated Chat Conversation',
                'description': 'Conversation escalated due to communication issues or customer frustration.',
                'category': 'escalation',
                'priority': 'high',
                'escalation_reason': 'Automatic escalation triggered',
                'communication_breakdown': context.get('communication_issues', []),
                'ai_failure_points': self._analyze_ai_failure_points(context)
            }
            
            ticket = self.db_service.create_support_ticket(ticket_data)
            
            escalation_message = (
                "I understand you're having difficulty, and I want to make sure you get the best help possible. "
                "I'm connecting you with one of our human customer service representatives who will be able to "
                "assist you more effectively. They'll be with you shortly."
            )
            
            if ticket:
                escalation_message += f" Your ticket number is {ticket['ticket_number']} for reference."
            
            return {
                'message': escalation_message,
                'source': 'escalation_handler',
                'confidence': 1.0,
                'escalated': True,
                'ticket_number': ticket['ticket_number'] if ticket else None
            }
            
        except Exception as e:
            current_app.logger.error(f"Error handling escalation: {e}")
            return {
                'message': "I'm connecting you with a human agent who can better assist you.",
                'source': 'escalation_handler',
                'confidence': 1.0,
                'escalated': True
            }
    
    def _analyze_ai_failure_points(self, context: Dict) -> List[Dict]:
        """Analyze where AI failed in the conversation"""
        try:
            failure_points = []
            
            # Check for repeated intents without resolution
            intents = context.get('intents', [])
            if len(intents) >= 3:
                intent_counts = {}
                for intent in intents:
                    intent_counts[intent] = intent_counts.get(intent, 0) + 1
                
                for intent, count in intent_counts.items():
                    if count >= 3:
                        failure_points.append({
                            'type': 'repeated_intent_failure',
                            'description': f"Failed to resolve {intent} after {count} attempts",
                            'intent': intent,
                            'attempts': count
                        })
            
            # Check for communication issues
            issues = context.get('communication_issues', [])
            for issue in issues:
                if issue.get('severity') in ['high', 'critical']:
                    failure_points.append({
                        'type': 'communication_failure',
                        'description': issue.get('description'),
                        'severity': issue.get('severity')
                    })
            
            return failure_points
            
        except Exception as e:
            current_app.logger.error(f"Error analyzing AI failure points: {e}")
            return []
    
    def _generate_bot_response(self, user_input: str, analysis: Dict, conversation_id: str) -> Dict:
        """Generate appropriate bot response with OpenAI enhancement"""
        try:
            intent = analysis.get('intent')
            entities = analysis.get('entities', [])
            sentiment = analysis.get('sentiment')
            context = self.conversation_context.get(conversation_id, {})
            
            # Handle balance inquiry with authentication
            if intent == 'balance_inquiry':
                return self._handle_balance_inquiry(context)
            
            # Handle authentication attempts
            if intent == 'authentication_attempt':
                return self._handle_authentication_attempt(user_input, entities, context)
            
            # Try knowledge base first for other intents
            kb_response = self._search_knowledge_base(user_input, intent, entities)
            if kb_response:
                return {
                    'message': kb_response['content'],
                    'source': 'knowledge_base',
                    'confidence': kb_response.get('confidence', 0.8),
                    'suggestions': kb_response.get('suggestions', [])
                }
            
            # Check if we should use OpenAI for enhanced response generation
            if self._should_use_openai_response(analysis, context):
                openai_response = self._generate_openai_response(intent, entities, context)
                if openai_response and not openai_response.get('error'):
                    return openai_response
            
            # Generate contextual response based on intent
            response = self._generate_intent_response(intent, entities, context, sentiment)
            
            # Add personalization based on user preferences
            response = self._personalize_response(response, context)
            
            # Add contextually aware quick replies and suggestions
            quick_replies = self._generate_quick_replies(intent, entities, context, conversation_id)
            suggestions = self._generate_suggestions(intent, entities, context, conversation_id)
            
            return {
                'message': response,
                'source': 'ai_model',
                'confidence': 0.7,
                'quick_replies': quick_replies,
                'suggestions': suggestions
            }
            
        except Exception as e:
            current_app.logger.error(f"Error generating bot response: {e}")
            return {
                'message': "I apologize, but I'm having trouble understanding. Could you please rephrase your question?",
                'source': 'fallback',
                'confidence': 0.5
            }
    
    def _search_knowledge_base(self, query: str, intent: str, entities: List) -> Optional[Dict]:
        """Search comprehensive bank knowledge base and web content for relevant response"""
        try:
            # For account opening queries, prioritize web scraped data as it's more current
            if intent == 'account_opening':
                return self._handle_account_opening_query(query, entities)
            
            # First, try to get contextual information based on intent
            context_info = self.bank_knowledge.get_contextual_information(intent, entities)
            
            # Search for query-specific information in static knowledge base
            search_results = self.bank_knowledge.search_knowledge(query)
            
            # Also search web scraped content for up-to-date information
            web_results = self.web_scraper.search_scraped_content(query, limit=3)
            
            # Combine results and prioritize
            best_response = None
            confidence = 0.0
            source_type = "knowledge_base"
            
            if search_results:
                best_match = search_results[0]
                content = best_match['content']
                
                # Generate a comprehensive response based on the knowledge
                response = self._format_knowledge_response(content, intent, query)
                best_response = response
                confidence = 0.9
                source_type = "knowledge_base"
            
            # Check if web results provide better or additional information
            if web_results and web_results[0]['relevance'] > 0.3:
                web_content = web_results[0]
                
                # If we have both sources, combine them
                if best_response:
                    combined_response = self._combine_knowledge_sources(
                        best_response, web_content, query, intent
                    )
                    return {
                        'content': combined_response,
                        'confidence': min(0.95, confidence + 0.1),
                        'category': 'combined_sources',
                        'web_source': web_content['url'],
                        'suggestions': self._get_knowledge_suggestions(intent, combined_response)
                    }
                else:
                    # Use web content as primary source
                    web_response = self._format_web_response(web_content, intent, query)
                    return {
                        'content': web_response,
                        'confidence': 0.8,
                        'category': 'web_content',
                        'web_source': web_content['url'],
                        'suggestions': self._get_web_suggestions(web_content)
                    }
            
            # Return knowledge base result if available
            if best_response:
                return {
                    'content': best_response,
                    'confidence': confidence,
                    'category': search_results[0]['category'],
                    'suggestions': self._get_knowledge_suggestions(intent, best_response)
                }
            
            # If no direct search results, provide contextual information
            elif context_info:
                response = self._format_contextual_response(context_info, intent, query)
                return {
                    'content': response,
                    'confidence': 0.7,
                    'category': 'contextual_info',
                    'suggestions': self._get_contextual_suggestions(intent)
                }
            
            return None
            
        except Exception as e:
            current_app.logger.error(f"Error searching knowledge sources: {e}")
            return None
    
    def _generate_intent_response(self, intent: str, entities: List, context: Dict, sentiment: str) -> str:
        """Generate response based on detected intent"""
        
        # Handle negative sentiment with empathy
        empathy_prefix = ""
        if sentiment == 'negative':
            empathy_prefix = "I understand this can be frustrating. Let me help you with that. "
        elif sentiment == 'positive':
            empathy_prefix = "I'm happy to help you with that! "
        
        # Intent-based responses for Amantin Financial Services
        intent_responses = {
            'greeting': "Hello! Welcome to Amantin Financial Services. I'm here to help you with your financial needs and banking questions. How may I assist you today?",
            'goodbye': "Thank you for choosing Amantin Financial Services! If you need any further assistance with your accounts or financial services, I'm here 24/7. Have a wonderful day!",
            'help': "I'm here to help with all your financial needs! I can assist you with account inquiries, transaction history, loan applications, investment questions, card services, and comprehensive financial planning. What specific assistance do you need?",
            'order_inquiry': "I'd be happy to help you with your card or checkbook order. Could you please provide your account number or the reference number for your order?",
            'account_help': "I can help you with your Amantin account. What specifically do you need assistance with? Account balance, transaction history, account settings, or something else?",
            'account_opening': "I'd be happy to help you open an account with Amantin & Kasei Community Bank! For individual accounts, you'll need: (1) Valid national ID, (2) Proof of address, (3) Initial deposit. We offer several account types: Basic Savings (GHS 20 minimum), Premium Savings (GHS 1000 minimum), Student Savings (GHS 10 minimum), and Current Accounts (GHS 100 minimum). Individual accounts can be opened same day with proper documentation. Would you like details about any specific account type or our current promotions?",
            'technical_support': "I'll help you resolve this technical issue with our Amantin platform. Can you provide more details about what's happening? Any error messages you're seeing?",
            'billing_inquiry': "I can assist with billing and fee questions. What specific charges or fees would you like me to explain?",
            'product_info': "I'd be happy to provide information about our Amantin financial products and services. Which service are you interested in learning about? Savings accounts, loans, credit cards, or investment options?",
            'complaint': empathy_prefix + "I sincerely apologize for any inconvenience with your Amantin experience. I want to help resolve this issue for you immediately. Can you provide more details about what happened?",
            'compliment': "Thank you so much for your kind words! We appreciate your trust in Amantin Financial Services. Is there anything else I can help you with today?",
            'refund_request': empathy_prefix + "I understand you'd like information about a refund or dispute. Let me help you with that. Can you provide your account details and transaction information?",
            'shipping_inquiry': "I can help you track your card or financial materials shipment. Do you have a tracking number or reference number for your order?",
            'return_request': "I can help you with card replacement or account changes. Can you tell me what specific Amantin service you need to modify or replace?",
            'transaction_inquiry': "I can help you with your transaction history and account activity. Would you like to check recent transactions, a specific payment, or your account balance?",
            'balance_inquiry': "I'd be happy to help you check your account balance. To protect your financial information, I'll need to verify your identity first.",
            'authentication_attempt': "I'm processing your authentication information. Please wait a moment...",
            'authentication_help': "I'll help you with the authentication process. To verify your identity and access your account securely, I need two pieces of information: (1) Your full account number, and (2) Your 4-digit PIN, which is the last 4 digits of the phone number registered with your account. For example, you can say 'My account is AMC00000003 and PIN is 4567'. Would you like to try authenticating now?",
            'loan_inquiry': "I'd be happy to help you with loan information. Are you interested in applying for a new loan, checking an existing loan status, or learning about our Amantin loan products and competitive rates?",
            'investment_inquiry': "I can assist you with investment and retirement planning questions. Are you looking for information about our Amantin investment products, retirement accounts, or portfolio management services?"
        }
        
        response = intent_responses.get(intent, 
            "I want to make sure I understand correctly. Could you provide a bit more detail about what you're looking for?")
        
        # Add context-aware additions
        if context.get('message_count', 0) > 1:
            previous_intents = context.get('intents', [])
            if len(previous_intents) >= 2 and previous_intents[-1] == previous_intents[-2]:
                response = f"Let me try a different approach to help you better. {response}"
        
        return empathy_prefix + response
    
    def _personalize_response(self, response: str, context: Dict) -> str:
        """Personalize response based on user context and preferences"""
        try:
            # Add context-based personalization
            user_prefs = context.get('user_preferences', {})
            
            # Adjust formality based on detected communication style
            if user_prefs.get('communication_style') == 'formal':
                response = response.replace("I'd", "I would").replace("you're", "you are")
            elif user_prefs.get('communication_style') == 'casual':
                # Keep casual tone
                pass
            
            # Add urgency acknowledgment if detected
            issues = context.get('communication_issues', [])
            urgent_issues = [i for i in issues if 'urgent' in i.get('type', '')]
            if urgent_issues:
                response = f"I understand this is urgent. {response}"
            
            return response
            
        except Exception as e:
            current_app.logger.error(f"Error personalizing response: {e}")
            return response
    
    def _generate_quick_replies(self, intent: str, entities: List, context: Dict = None, conversation_id: str = None) -> List[str]:
        """Generate contextually aware quick reply options based on intent and conversation state"""
        from flask import session
        
        # Check authentication state
        authenticated = session.get('authenticated', False)
        customer_id = session.get('customer_id')
        
        # Get conversation context for better suggestions
        conv_context = self.conversation_context.get(conversation_id, {}) if conversation_id else {}
        previous_intents = conv_context.get('intents', [])
        message_count = conv_context.get('message_count', 0)
        
        # Context-aware quick replies based on authentication state and conversation flow
        if intent == 'greeting':
            if authenticated:
                return ["Check my balance", "Recent transactions", "Transfer money", "Account settings"]
            else:
                return ["Check account balance", "Login to my account", "Open new account", "Contact support"]
        
        elif intent == 'balance_inquiry':
            if not authenticated:
                return ["I want to authenticate", "Help me login", "What info do I need?", "Forgot my PIN"]
            else:
                # Customer is authenticated and asking for balance
                return ["Show recent transactions", "Transfer money", "Account statements", "Log out securely"]
        
        elif intent == 'authentication_attempt':
            # During authentication process
            return ["Try different account", "I forgot my PIN", "Contact support", "Help with login"]
        
        elif intent == 'authentication_help':
            # Customer needs help with authentication process
            return ["I'm ready to authenticate", "What is my PIN?", "Forgot account number", "Contact support"]
        
        elif intent == 'account_help':
            if authenticated:
                return ["Check balance", "View transactions", "Account settings", "Download statements"]
            else:
                return ["Login help", "Reset password", "Account recovery", "New account signup"]
        
        elif intent == 'transaction_inquiry':
            if authenticated:
                return ["Check balance", "Download statement", "Dispute transaction", "Set up alerts"]
            else:
                return ["Login first", "Authentication help", "Contact support", "Account access"]
        
        elif intent == 'technical_support':
            return ["Try refresh page", "Clear browser cache", "Mobile app help", "Contact IT support"]
        
        elif intent == 'billing_inquiry':
            if authenticated:
                return ["View account fees", "Payment history", "Dispute charge", "Fee explanation"]
            else:
                return ["Login to view fees", "Fee schedule", "Contact billing", "Account access"]
        
        elif intent == 'loan_inquiry':
            return ["Check loan rates", "Apply for loan", "Loan calculator", "Speak to advisor"]
        
        elif intent == 'investment_inquiry':
            return ["Investment options", "Portfolio review", "Risk assessment", "Speak to advisor"]
        
        # Conversation flow based suggestions
        elif intent == 'help':
            if message_count > 3:
                # User seems stuck, offer escalation
                return ["Talk to human agent", "Call customer service", "Email support", "Try different question"]
            else:
                return ["Account services", "Banking help", "Technical support", "Investment advice"]
        
        elif intent == 'goodbye':
            if authenticated:
                return ["Log out securely", "Quick balance check", "Set up alerts", "Nothing else thanks"]
            else:
                return ["Login later", "Open account", "Contact info", "Thanks goodbye"]
        
        # Fallback with context awareness
        if authenticated:
            return ["Check my balance", "Recent activity", "Account settings", "Log out"]
        else:
            return ["Login to account", "Balance inquiry", "Open account", "Get help"]
    
    def _generate_suggestions(self, intent: str, entities: List, context: Dict = None, conversation_id: str = None) -> List[str]:
        """Generate contextually aware helpful suggestions based on conversation state"""
        from flask import session
        
        # Check authentication and conversation state
        authenticated = session.get('authenticated', False)
        customer_id = session.get('customer_id')
        
        # Get conversation context
        conv_context = self.conversation_context.get(conversation_id, {}) if conversation_id else {}
        previous_intents = conv_context.get('intents', [])
        message_count = conv_context.get('message_count', 0)
        issues = conv_context.get('communication_issues', [])
        
        # Context-aware suggestions
        if intent == 'balance_inquiry':
            if not authenticated:
                return [
                    "Have your account number ready",
                    "Your PIN is the last 4 digits of your phone number",
                    "Make sure you're using the phone number registered with your account"
                ]
            else:
                return [
                    "You can ask about recent transactions",
                    "I can help you transfer money",
                    "Ask me about account settings or alerts"
                ]
        
        elif intent == 'authentication_attempt':
            return [
                "Double-check your account number format",
                "PIN should be exactly 4 digits",
                "Contact support if you forgot your details"
            ]
        
        elif intent == 'authentication_help':
            return [
                "Your PIN is the last 4 digits of your registered phone number",
                "You can say 'My account is [number] and PIN is [4 digits]'",
                "Contact support if you don't remember your account details"
            ]
        
        elif intent == 'account_help':
            if not authenticated:
                return [
                    "Login first to access account features",
                    "Use your registered phone number",
                    "Contact support for account recovery"
                ]
            else:
                return [
                    "Try being more specific about what you need",
                    "I can help with balance, transactions, or settings",
                    "Ask me about transfers or account management"
                ]
        
        elif intent == 'transaction_inquiry':
            if authenticated:
                return [
                    "I can show recent transactions",
                    "Ask about specific transaction types",
                    "Request statements for specific periods"
                ]
            else:
                return [
                    "Login to view your transaction history",
                    "Authentication required for transaction details",
                    "Contact support for account access"
                ]
        
        elif intent == 'technical_support':
            suggestions = ["Try refreshing the page", "Clear browser cache and cookies"]
            if message_count > 2:
                suggestions.append("Consider contacting IT support directly")
            suggestions.append("Update your browser or mobile app")
            return suggestions
        
        elif intent == 'billing_inquiry':
            if authenticated:
                return [
                    "Check your account statements for fee details",
                    "I can explain specific charges",
                    "Ask about fee waivers or reductions"
                ]
            else:
                return [
                    "Login to view detailed billing information",
                    "Check our fee schedule online",
                    "Contact billing department for specific questions"
                ]
        
        # Conversation flow based suggestions
        elif intent == 'help':
            if len(issues) > 0:
                return [
                    "Let me connect you with a human agent",
                    "Try rephrasing your question",
                    "Be more specific about what you need help with"
                ]
            elif message_count > 5:
                return [
                    "Would you like to speak with a human agent?",
                    "Try asking a more specific question",
                    "Let me know if you'd like to start over"
                ]
            else:
                return [
                    "Be specific about your banking need",
                    "I can help with accounts, loans, or investments",
                    "Ask me about balance, transactions, or services"
                ]
        
        elif intent == 'greeting':
            return [
                "Tell me what banking service you need",
                "I can help with account questions or services",
                "Be specific about how I can assist you today"
            ]
        
        # Pattern detection for repeated intents
        if len(previous_intents) >= 2 and previous_intents[-1] == previous_intents[-2]:
            return [
                "Try rephrasing your question differently",
                "Would you like to speak with a human agent?",
                "Let me know if you need help with something else"
            ]
        
        # Default contextual suggestions
        if authenticated:
            return [
                "Ask me about your account balance or transactions",
                "I can help with transfers and account management",
                "Let me know if you need specific account information"
            ]
        else:
            return [
                "Login first to access personalized banking services",
                "Be specific about your banking question",
                "Contact support if you need account access help"
            ]
    
    def _update_conversation_metrics(self, conversation_id: str, analysis: Dict, response: Dict):
        """Update conversation-level metrics"""
        try:
            context = self.conversation_context.get(conversation_id, {})
            
            # Calculate communication effectiveness
            effectiveness_score = self._calculate_communication_effectiveness(context, analysis, response)
            
            # Update database with metrics
            # This would typically update the conversation record with new metrics
            
        except Exception as e:
            current_app.logger.error(f"Error updating conversation metrics: {e}")
    
    def _calculate_communication_effectiveness(self, context: Dict, analysis: Dict, response: Dict) -> float:
        """Calculate how effective the communication has been"""
        try:
            score = 1.0
            
            # Penalize for communication issues
            issues = context.get('communication_issues', [])
            issue_penalty = len(issues) * 0.1
            score -= min(issue_penalty, 0.5)
            
            # Penalize for negative sentiment trend
            sentiment_history = context.get('sentiment_history', [])
            if len(sentiment_history) >= 2:
                recent_scores = [s['score'] for s in sentiment_history[-2:]]
                if all(s < 0 for s in recent_scores):
                    score -= 0.2
            
            # Reward for consistent intent handling
            intents = context.get('intents', [])
            if len(intents) >= 2:
                intent_diversity = len(set(intents[-5:])) / min(len(intents[-5:]), 5)
                if intent_diversity > 0.6:  # Good variety means progress
                    score += 0.1
            
            # Response confidence affects effectiveness
            confidence = response.get('confidence', 0.5)
            score = score * confidence
            
            return max(0.0, min(1.0, score))
            
        except Exception as e:
            current_app.logger.error(f"Error calculating communication effectiveness: {e}")
            return 0.5
    
    def _handle_balance_inquiry(self, context: Dict) -> Dict:
        """Handle balance inquiry with authentication check"""
        try:
            from flask import session
            
            # Check if customer is authenticated
            customer_id = session.get('customer_id')
            authenticated = session.get('authenticated', False)
            
            if not customer_id or not authenticated:
                return {
                    'message': """To check your account balance, I need to verify your identity first for security purposes.

Please provide:
1. Your account number
2. Your 4-digit PIN (last 4 digits of your phone number)

You can authenticate by saying something like: "My account is 123456789 and PIN is 1234" 

Or you can use the authentication button if available.""",
                    'source': 'security_handler',
                    'confidence': 1.0,
                    'quick_replies': ['I have my account info', 'Help with authentication', 'What is my PIN?', 'Forgot account number'],
                    'suggestions': ['Have your account number ready', 'Your PIN is the last 4 digits of your registered phone number', 'Contact support if you need account recovery'],
                    'requires_auth': True
                }
            
            # Customer is authenticated, get balance
            balance_info = self.db_service.get_customer_account_balance(customer_id)
            
            if balance_info:
                name = balance_info['account_holder']
                balance = balance_info['account_balance']
                currency = balance_info['account_currency']
                account_number = balance_info['account_number']
                account_type = balance_info['account_type']
                
                # Mask account number for security (show only last 4 digits)
                masked_account = f"***{account_number[-4:]}"
                
                return {
                    'message': f"""Account Balance Information

Hello {name}! Here's your current balance:

Account: {masked_account} ({account_type.title()})
Current Balance: {currency} {balance:,.2f}

Is there anything else you'd like to know about your account?""",
                    'source': 'balance_service',
                    'confidence': 1.0,
                    'quick_replies': ['Show recent transactions', 'Transfer money', 'Download statement', 'Account settings'],
                    'suggestions': ['Ask about recent transactions to see account activity', 'I can help you transfer money between accounts', 'Request account statements for specific periods', 'Update account settings or alerts']
                }
            else:
                return {
                    'message': "I'm sorry, I'm having trouble accessing your balance information right now. Please try again or contact customer service for assistance.",
                    'source': 'error_handler',
                    'confidence': 0.3,
                    'quick_replies': ['Try again', 'Contact support', 'Help with other services'],
                    'suggestions': ['Check your internet connection', 'Try refreshing and authenticating again']
                }
                
        except Exception as e:
            current_app.logger.error(f"Error handling balance inquiry: {e}")
            return {
                'message': "I encountered an error while trying to access your balance. Please try again or contact our support team.",
                'source': 'error_handler',
                'confidence': 0.2
            }

    def _handle_authentication_attempt(self, user_input: str, entities: List, context: Dict) -> Dict:
        """Handle customer authentication attempt"""
        try:
            from flask import session
            import re
            
            # Extract account number and PIN from user input
            account_pattern = r'account.*?(\d{6,12})'
            pin_pattern = r'pin.*?(\d{4})'
            
            account_match = re.search(account_pattern, user_input.lower())
            pin_match = re.search(pin_pattern, user_input.lower())
            
            if account_match and pin_match:
                account_number = account_match.group(1)
                pin = pin_match.group(1)
                
                # Attempt authentication
                customer = self.db_service.authenticate_customer(account_number, pin)
                
                if customer:
                    # Store customer info in session
                    session['customer_id'] = customer['id']
                    session['authenticated'] = True
                    session['account_number'] = customer['account_number']
                    
                    customer_name = customer['full_name'] or customer['company_name']
                    
                    return {
                        'message': f"""✅ **Authentication Successful!**

Welcome {customer_name}! You are now securely logged in to your Amantin account.

I can now help you with:
• Check your account balance
• View recent transactions  
• Account information and settings
• Transfer money and payments

What would you like to do first?""",
                        'source': 'authentication_service',
                        'confidence': 1.0,
                        'quick_replies': ['Check my balance', 'Recent transactions', 'Account details', 'Transfer money'],
                        'suggestions': ['Your session is secure and encrypted', 'Ask me about any banking service']
                    }
                else:
                    return {
                        'message': """❌ **Authentication Failed**

I couldn't verify your credentials. Please check:

• Your account number is correct (6-12 digits)
• Your PIN is correct (last 4 digits of your registered phone number)

Please try again or contact customer service if you continue having issues.

Example: "My account is 123456789 and PIN is 5678" """,
                        'source': 'authentication_service',
                        'confidence': 0.8,
                        'quick_replies': ['Try again', 'Contact support', 'Forgot my PIN'],
                        'suggestions': ['Double-check your account number', 'Your PIN is the last 4 digits of your phone number']
                    }
            else:
                return {
                    'message': """🔍 **Authentication Information Needed**

I need both your account number and PIN to authenticate you securely.

Please provide them in this format:
"My account is [account number] and PIN is [4-digit PIN]"

For example: "My account is 123456789 and PIN is 5678"

Your PIN is the last 4 digits of your registered phone number.""",
                    'source': 'authentication_service',
                    'confidence': 0.9,
                    'quick_replies': ['Let me try again', 'What\'s my PIN?', 'Contact support'],
                    'suggestions': ['Use the exact format shown above', 'Your PIN is from your registered phone number']
                }
                
        except Exception as e:
            current_app.logger.error(f"Error handling authentication attempt: {e}")
            return {
                'message': "I encountered an error during authentication. Please try again or contact customer service.",
                'source': 'error_handler',
                'confidence': 0.2
            }

    def _create_error_response(self, message: str) -> Dict:
        """Create standardized error response"""
        return {
            'success': False,
            'message': message,
            'error': True,
            'conversation_id': None,
            'source': 'error_handler'
        }
    
    
    def _should_use_openai_response(self, analysis: Dict, context: Dict) -> bool:
        """
        Determine if OpenAI should be used for enhanced response generation
        Now uses hybrid manager for intelligent decision making
        """
        if not self.openai_service or not self.openai_service.is_enabled():
            return False
        
        if not self.hybrid_manager:
            # Fallback to simple logic if hybrid manager not available
            return (analysis.get('intent_confidence', 1.0) < 0.8 or 
                   analysis.get('intent') == 'unknown' or
                   analysis.get('sentiment') == 'negative')
        
        # Use hybrid manager for intelligent decision
        return self.hybrid_manager.should_use_openai_for_response(
            analysis.get('intent', 'unknown'), 
            analysis, 
            context
        )
    
    def _generate_openai_response(self, intent: str, entities: Dict, context: Dict) -> Dict:
        """
        Generate enhanced response using OpenAI
        """
        try:
            if not self.openai_service:
                return None
            
            # Prepare customer data for OpenAI
            customer_data = self._prepare_customer_data_for_openai(context)
            
            # Get conversation history for context
            conversation_history = self._get_recent_conversation_history(context.get('conversation_id'))
            
            # Generate response using OpenAI
            result = self.openai_service.generate_response(
                intent=intent,
                entities=entities,
                customer_data=customer_data,
                conversation_history=conversation_history
            )
            
            if result and not result.get('error'):
                result['source'] = 'openai'
                result['confidence'] = 0.9  # High confidence for OpenAI responses
                return result
            
            return None
            
        except Exception as e:
            print(f"Error generating OpenAI response: {e}")
            return None
    
    def _prepare_customer_data_for_openai(self, context: Dict) -> Dict:
        """
        Prepare customer data for OpenAI while maintaining privacy
        """
        return {
            'authenticated': context.get('authenticated', False),
            'name': context.get('customer_name', 'valued customer'),
            'has_account_info': bool(context.get('customer_id')),
            'session_length': len(context.get('messages', [])),
            'previous_intents': [msg.get('intent') for msg in context.get('messages', [])[-3:]],
            'conversation_flow': context.get('conversation_flow', [])
        }
    
    def _get_recent_conversation_history(self, conversation_id: str) -> List[Dict]:
        """
        Get recent conversation history for OpenAI context
        """
        try:
            if not conversation_id:
                return []
            
            # Get last 5 messages for context
            messages = self.db_service.get_conversation_messages(conversation_id, limit=5)
            
            # Format for OpenAI context
            history = []
            for msg in messages:
                history.append({
                    'role': 'user' if msg['message_type'] == 'user' else 'assistant',
                    'content': msg['content'][:200],  # Truncate for token limits
                    'intent': msg.get('intent')
                })
            
            return history
            
        except Exception as e:
            print(f"Error getting conversation history: {e}")
            return []

    def end_conversation(self, conversation_id: str, satisfaction_score: float = None) -> bool:
        """End a conversation and update metrics"""
        try:
            # Update conversation status
            self.db_service.update_conversation_status(conversation_id, 'resolved', satisfaction_score)
            
            # Clean up context
            if conversation_id in self.conversation_context:
                del self.conversation_context[conversation_id]
            
            # Update daily analytics
            self.db_service.update_daily_analytics()
            
            return True
            
        except Exception as e:
            current_app.logger.error(f"Error ending conversation: {e}")
            return False
    
    def get_conversation_history(self, conversation_id: str, limit: int = 50) -> List[Dict]:
        """Get conversation message history"""
        try:
            return self.db_service.get_conversation_messages(conversation_id, limit)
        except Exception as e:
            current_app.logger.error(f"Error getting conversation history: {e}")
            return []
    
    def _format_knowledge_response(self, content: Dict, intent: str, query: str) -> str:
        """Format knowledge base content into a user-friendly response"""
        try:
            # Handle different types of knowledge content
            if intent == 'loan_inquiry':
                return self._format_loan_information(content)
            elif intent == 'card_services':
                return self._format_card_information(content)
            elif intent == 'investment_inquiry':
                return self._format_investment_information(content)
            elif intent == 'branch_inquiry':
                return self._format_branch_information(content)
            elif 'fee' in query.lower() or 'rate' in query.lower():
                return self._format_fees_and_rates(content)
            else:
                return self._format_general_information(content, query)
        except Exception as e:
            current_app.logger.error(f"Error formatting knowledge response: {e}")
            return "I found some information about your query. Please visit our branch or call customer service for detailed assistance."
    
    def _format_loan_information(self, content: Dict) -> str:
        """Format loan product information"""
        if 'products_services' in content and 'loans' in content['products_services']:
            loans = content['products_services']['loans']
            response = "Here are our available loan products:\n\n"
            
            for loan_type, products in loans.items():
                if loan_type == 'personal_loans':
                    response += "💰 **Personal Loans:**\n"
                elif loan_type == 'business_loans':
                    response += "🏢 **Business Loans:**\n"
                elif loan_type == 'mortgages':
                    response += "🏠 **Mortgages:**\n"
                
                for product_name, details in products.items():
                    response += f"• **{details['name']}**: {details['amount']} at {details['interest_rate']}\n"
                    response += f"  Tenure: {details['tenure']}\n\n"
            
            response += "Would you like to apply for any of these loans or need more details about a specific product?"
            return response
        
        return "We offer various loan products including personal loans, business loans, and mortgages. Visit our branch or call us for personalized loan options."
    
    def _format_card_information(self, content: Dict) -> str:
        """Format card services information"""
        if 'products_services' in content and 'cards' in content['products_services']:
            cards = content['products_services']['cards']
            response = "Here are our card services:\n\n"
            
            if 'debit_cards' in cards:
                response += "💳 **Debit Cards:**\n"
                for card_name, details in cards['debit_cards'].items():
                    response += f"• **{details['name']}**: {details['annual_fee']} annual fee\n"
                    response += f"  Daily limits: {details['withdrawal_limit']} withdrawal, {details['purchase_limit']} purchase\n\n"
            
            if 'credit_cards' in cards:
                response += "💎 **Credit Cards:**\n"
                for card_name, details in cards['credit_cards'].items():
                    response += f"• **{details['name']}**: {details['credit_limit']} credit limit\n"
                    response += f"  Annual fee: {details['annual_fee']}, Interest: {details['interest_rate']}\n\n"
            
            response += "Would you like to apply for a new card or need help with an existing one?"
            return response
        
        return "We offer various debit and credit cards. Visit our branch or use our mobile app to apply for a card that suits your needs."
    
    def _format_investment_information(self, content: Dict) -> str:
        """Format investment and savings information"""
        if 'products_services' in content and 'accounts' in content['products_services']:
            accounts = content['products_services']['accounts']
            response = "Here are our investment and savings options:\n\n"
            
            if 'fixed_deposits' in accounts:
                response += "🏦 **Fixed Deposits:**\n"
                for fd_name, details in accounts['fixed_deposits'].items():
                    response += f"• **{details['name']}**: {details['interest_rate']}\n"
                    response += f"  Tenure: {details['tenure']}, Minimum: {details['minimum_amount']}\n\n"
            
            if 'savings' in accounts:
                response += "💰 **Savings Accounts:**\n"
                for savings_name, details in accounts['savings'].items():
                    response += f"• **{details['name']}**: {details['interest_rate']}\n"
                    response += f"  Minimum balance: {details['minimum_balance']}\n\n"
            
            response += "💡 *This is educational information only, not financial advice. Please consult with a licensed financial advisor for personalized guidance.*"
            return response
        
        return "We offer various investment options including fixed deposits, savings accounts, and investment advisory services. Contact us to discuss your investment goals."
    
    def _format_branch_information(self, content: Dict) -> str:
        """Format branch and ATM information"""
        if 'branches_atms' in content:
            branch_info = content['branches_atms']
            response = "Here's our branch and ATM information:\n\n"
            
            if 'branches' in branch_info:
                response += "🏢 **Our Branches:**\n"
                for branch_id, details in branch_info['branches'].items():
                    response += f"• **{details['name']}**\n"
                    response += f"  📍 {details['address']}\n"
                    response += f"  📞 {details['phone']}\n"
                    response += f"  🕒 {details['hours']}\n\n"
            
            if 'atms' in branch_info:
                atm_info = branch_info['atms']
                response += f"🏧 **ATM Network:**\n"
                response += f"• {atm_info['network_size']} across Ghana\n"
                response += f"• Locations: {', '.join(atm_info['locations'])}\n"
                response += f"• Services: {', '.join(atm_info['services'])}\n\n"
            
            response += "Visit any of our branches for personalized service or use our ATMs for convenient 24/7 banking."
            return response
        
        return "We have multiple branches and ATMs across Ghana. Use our branch locator in the mobile app or visit our website for the nearest location."
    
    def _format_fees_and_rates(self, content: Dict) -> str:
        """Format fees and rates information"""
        if 'fees_rates' in content:
            fees = content['fees_rates']
            response = "Here's our current fees and rates:\n\n"
            
            if 'account_fees' in fees:
                response += "💰 **Account Fees:**\n"
                for fee_type, amount in fees['account_fees'].items():
                    response += f"• {fee_type.replace('_', ' ').title()}: {amount}\n"
                response += "\n"
            
            if 'transaction_fees' in fees:
                response += "💳 **Transaction Fees:**\n"
                for fee_type, amount in fees['transaction_fees'].items():
                    response += f"• {fee_type.replace('_', ' ').title()}: {amount}\n"
                response += "\n"
            
            if 'deposit_rates' in fees:
                response += "📈 **Interest Rates:**\n"
                for rate_type, rate in fees['deposit_rates'].items():
                    response += f"• {rate_type.replace('_', ' ').title()}: {rate}\n"
                response += "\n"
            
            response += "*Rates and fees are subject to change. Contact us for the most current information.*"
            return response
        
        return "Our fees and rates are competitive and transparent. Please contact us or visit our website for detailed fee schedules and current rates."
    
    def _format_general_information(self, content: Dict, query: str) -> str:
        """Format general bank information"""
        if 'bank_info' in content:
            bank_info = content['bank_info']
            response = f"**About {bank_info['name']}:**\n\n"
            response += f"🏛️ **Established:** {bank_info['established']}\n"
            response += f"🎯 **Mission:** {bank_info['mission']}\n\n"
            response += f"📊 **Key Facts:**\n"
            response += f"• {bank_info['customers']} satisfied customers\n"
            response += f"• {bank_info['assets']} in assets\n"
            response += f"• Licensed by Bank of Ghana\n\n"
            response += "How else can I help you with your banking needs today?"
            return response
        
        return "Thank you for your interest in Amantin Financial Services. We're here to help with all your banking needs. What specific information can I provide you?"
    
    def _format_contextual_response(self, context_info: Dict, intent: str, query: str) -> str:
        """Format contextual response when specific information isn't found"""
        response = "Based on your question, here's some helpful information:\n\n"
        
        if intent == 'technical_support':
            response += "🔧 **Technical Support:**\n"
            response += "• Try refreshing your browser or restarting the app\n"
            response += "• Check your internet connection\n"
            response += "• Clear your browser cache\n"
            response += "• Contact our 24/7 support: 0302-123-456\n\n"
        
        elif intent == 'account_help':
            response += "💼 **Account Assistance:**\n"
            response += "• Visit any branch with valid ID\n"
            response += "• Use mobile banking for quick tasks\n"
            response += "• Call customer service: 0302-123-456\n"
            response += "• Email us: support@amantin.com\n\n"
        
        response += "Is there anything specific I can help you with today?"
        return response
    
    def _get_knowledge_suggestions(self, intent: str, content: Dict) -> List[str]:
        """Generate suggestions based on knowledge content"""
        suggestions = []
        
        if intent == 'loan_inquiry':
            suggestions = [
                "Apply for a personal loan",
                "Calculate loan eligibility",
                "Compare loan products",
                "Schedule loan consultation"
            ]
        elif intent == 'card_services':
            suggestions = [
                "Apply for a new card",
                "Check card limits",
                "Report lost/stolen card",
                "Request PIN reset"
            ]
        elif intent == 'investment_inquiry':
            suggestions = [
                "Open fixed deposit",
                "Compare investment options",
                "Schedule financial advisory",
                "Learn about savings plans"
            ]
        else:
            suggestions = [
                "Visit nearest branch",
                "Contact customer service",
                "Use mobile banking",
                "Check our website"
            ]
        
        return suggestions[:3]  # Return top 3 suggestions
    
    def _get_contextual_suggestions(self, intent: str) -> List[str]:
        """Generate contextual suggestions"""
        suggestions_map = {
            'technical_support': ["Contact tech support", "Try mobile app", "Visit branch"],
            'account_help': ["Call customer service", "Visit branch", "Use online banking"],
            'general': ["How can I help you?", "What do you need?", "Ask me anything"]
        }
        
        return suggestions_map.get(intent, suggestions_map['general'])
    
    def _format_web_response(self, web_content: Dict, intent: str, query: str) -> str:
        """Format web scraped content into a conversational response"""
        try:
            title = web_content.get('title', '')
            snippet = web_content.get('snippet', '')
            url = web_content.get('url', '')
            
            response = ""
            
            # Add context based on intent
            if intent == 'loan_inquiry':
                response += "Based on the latest information from our website:\n\n"
            elif intent == 'account_inquiry':
                response += "Here's the most current information about our accounts:\n\n"
            elif intent == 'rate_inquiry':
                response += "According to our current rates and information:\n\n"
            else:
                response += "Here's what I found on our website:\n\n"
            
            # Add the main content
            if title and title.lower() not in snippet.lower():
                response += f"**{title}**\n\n"
            
            response += snippet
            
            # Add source reference
            if url:
                response += f"\n\n*Source: {url}*"
            
            # Add helpful note
            response += "\n\nFor the most up-to-date information, please visit our website or contact us directly."
            
            return response
            
        except Exception as e:
            return "I found some information on our website, but I'm having trouble formatting it. Please visit our website for the latest details."
    
    def _combine_knowledge_sources(self, knowledge_response: str, web_content: Dict, query: str, intent: str) -> str:
        """Combine static knowledge base response with web content"""
        try:
            web_snippet = web_content.get('snippet', '')
            web_title = web_content.get('title', '')
            web_url = web_content.get('url', '')
            
            # Start with the knowledge base response
            combined = knowledge_response
            
            # Add web content if it provides additional value
            if web_snippet and len(web_snippet) > 50:
                combined += "\n\n**Latest Information from Our Website:**\n"
                
                if web_title:
                    combined += f"*{web_title}*\n"
                
                # Avoid duplicating content
                if not any(phrase in knowledge_response.lower() for phrase in web_snippet.lower().split()[:10]):
                    combined += web_snippet
                
                if web_url:
                    combined += f"\n\n*Source: {web_url}*"
            
            combined += "\n\nThis combines our institutional knowledge with the latest website information to give you the most complete answer."
            
            return combined
            
        except Exception as e:
            return knowledge_response  # Fall back to knowledge base response
    
    def _get_web_suggestions(self, web_content: Dict) -> List[str]:
        """Generate suggestions based on web content"""
        suggestions = []
        
        url = web_content.get('url', '')
        title = web_content.get('title', '').lower()
        
        # Generate suggestions based on content type
        if 'loan' in title:
            suggestions = ["Tell me about loan requirements", "What are current loan rates?", "How do I apply for a loan?"]
        elif 'account' in title:
            suggestions = ["What account types do you offer?", "How do I open an account?", "What are the account fees?"]
        elif 'rate' in title or 'interest' in title:
            suggestions = ["Current interest rates", "Compare account rates", "When do rates change?"]
        elif 'branch' in title or 'location' in title:
            suggestions = ["Find nearest branch", "Branch hours", "ATM locations"]
        else:
            suggestions = ["Visit our website", "Contact customer service", "Learn more about our services"]
        
        return suggestions[:3]  # Limit to 3 suggestions
    
    def configure_website_urls(self, urls: List[str]):
        """Configure bank website URLs for scraping"""
        self.web_scraper.add_bank_urls(urls)
    
    def scrape_website_content(self, max_pages: int = 20):
        """Scrape configured website URLs for current content"""
        try:
            return self.web_scraper.scrape_bank_website(max_pages)
        except Exception as e:
            current_app.logger.error(f"Error scraping website: {e}")
            return {'error': str(e)}
    
    def get_web_content_status(self) -> Dict:
        """Get status of web scraped content"""
        return self.web_scraper.get_cached_content_summary()
    
    def _handle_account_opening_query(self, query: str, entities: List) -> Optional[Dict]:
        """Handle account opening queries with synchronized scraped data"""
        try:
            # Search web scraped content for account-related information
            web_results = self.web_scraper.search_scraped_content("account", limit=5)
            
            # Search knowledge base for account information
            kb_results = self.bank_knowledge.search_knowledge("account")
            
            # Build comprehensive response from both sources
            response_parts = []
            
            # Start with web scraped information (most current)
            if web_results:
                account_info = []
                for result in web_results[:3]:  # Top 3 most relevant
                    if result['relevance'] > 0.5:  # Only high-relevance results
                        snippet = result['snippet'][:200] + "..." if len(result['snippet']) > 200 else result['snippet']
                        account_info.append({
                            'content': snippet,
                            'source': result['url'],
                            'relevance': result['relevance']
                        })
                
                if account_info:
                    response_parts.append("📋 **Account Opening Information (Latest from our website):**")
                    for info in account_info:
                        response_parts.append(f"• {info['content']}")
            
            # Add knowledge base information for structured details
            if kb_results:
                for kb_item in kb_results:
                    if kb_item['category'] == 'products_services':
                        accounts = kb_item['content'].get('accounts', {})
                        if accounts:
                            response_parts.append("\n💼 **Available Account Types:**")
                            
                            # Savings accounts
                            if 'savings' in accounts:
                                savings = accounts['savings']
                                response_parts.append("**Savings Accounts:**")
                                for acc_type, details in savings.items():
                                    name = details.get('name', acc_type.replace('_', ' ').title())
                                    min_bal = details.get('minimum_balance', 'N/A')
                                    rate = details.get('interest_rate', 'N/A')
                                    response_parts.append(f"• {name}: {min_bal} minimum, {rate} interest")
                            
                            # Current accounts
                            if 'current' in accounts:
                                current = accounts['current']
                                response_parts.append("\n**Current Accounts:**")
                                for acc_type, details in current.items():
                                    name = details.get('name', acc_type.replace('_', ' ').title())
                                    min_bal = details.get('minimum_balance', 'N/A')
                                    response_parts.append(f"• {name}: {min_bal} minimum balance")
                    
                    elif kb_item['category'] == 'policies':
                        policies = kb_item['content']
                        if 'account_opening' in policies:
                            opening_info = policies['account_opening']
                            
                            if 'individual' in opening_info:
                                individual = opening_info['individual']
                                response_parts.append("\n📋 **Requirements for Individual Accounts:**")
                                docs = individual.get('required_documents', [])
                                for doc in docs:
                                    response_parts.append(f"• {doc}")
                                
                                min_age = individual.get('minimum_age')
                                processing = individual.get('processing_time')
                                if min_age:
                                    response_parts.append(f"• Minimum age: {min_age} years")
                                if processing:
                                    response_parts.append(f"• Processing time: {processing}")
                            
                            if 'business' in opening_info:
                                business = opening_info['business']
                                response_parts.append("\n🏢 **Requirements for Business Accounts:**")
                                docs = business.get('required_documents', [])
                                for doc in docs:
                                    response_parts.append(f"• {doc}")
                                
                                processing = business.get('processing_time')
                                min_bal = business.get('minimum_balance')
                                if processing:
                                    response_parts.append(f"• Processing time: {processing}")
                                if min_bal:
                                    response_parts.append(f"• Minimum balance: {min_bal}")
            
            # Add current promotions if available
            if kb_results:
                for kb_item in kb_results:
                    if kb_item['category'] == 'promotions':
                        promos = kb_item['content'].get('active_promotions', {})
                        if promos:
                            response_parts.append("\n🎉 **Current Promotions:**")
                            for promo_key, promo in promos.items():
                                name = promo.get('name', promo_key.replace('_', ' ').title())
                                desc = promo.get('description', '')
                                response_parts.append(f"• {name}: {desc}")
            
            # Combine all parts
            if response_parts:
                final_response = "\n".join(response_parts)
                final_response += "\n\n📞 **Ready to get started?** Visit https://amankacombank.com or call 0302-123-456 for assistance!"
                
                return {
                    'content': final_response,
                    'confidence': 0.95,
                    'category': 'synchronized_account_info',
                    'suggestions': [
                        "Tell me about specific account types",
                        "What documents do I need?",
                        "What are current promotions?",
                        "How long does it take?"
                    ]
                }
            
            return None
            
        except Exception as e:
            current_app.logger.error(f"Error handling account opening query: {e}")
            return None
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
                response_parts.append("\n🌐 **Latest Information:**")
                snippet = web_results[0]['snippet'][:120] + "..."
                response_parts.append(f"• {snippet}")
            
            response_parts.append("\n📞 **Apply Now:** Call 0302-123-456 or visit any branch!")
            
            return {
                'content': "\n".join(response_parts),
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
                response_parts.append("\n🌐 **Current Information:**")
                snippet = web_results[0]['snippet'][:120] + "..."
                response_parts.append(f"• {snippet}")
            
            response_parts.append("\n📞 **Open Account:** Call 0302-123-456 or visit any branch!")
            
            return {
                'content': "\n".join(response_parts),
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
            
            response_parts.append("\n📞 **Apply for Card:** Call 0302-123-456 or visit any branch!")
            
            return {
                'content': "\n".join(response_parts),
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
            
            response_parts.append("\n📞 **Get Started:** Download our app or call 0302-123-456!")
            
            return {
                'content': "\n".join(response_parts),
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
                        response_parts.append("\n🏧 **ATM Network:** Available 24/7 at all branch locations and partner sites")
            
            response_parts.append("\n📞 **Contact:** Call 0302-123-456 for directions!")
            
            return {
                'content': "\n".join(response_parts),
                'confidence': 0.90,
                'category': 'integrated_branch_atm_inquiry',
                'suggestions': ["Nearest branch location", "Branch working hours", "ATM locations"]
            }
        except Exception as e:
            current_app.logger.error(f"Error handling branch ATM inquiry: {e}")
            return None

    def optimize_response_for_voice(self, response_text: str, is_voice_input: bool = False) -> str:
        """
        Optimize response text for voice output
        Makes responses more conversational and voice-friendly
        """
        if not is_voice_input:
            return response_text
        
        # Remove markdown formatting for voice
        import re
        
        # Remove markdown bold/italic
        response_text = re.sub(r'\*\*(.*?)\*\*', r'\1', response_text)
        response_text = re.sub(r'\*(.*?)\*', r'\1', response_text)
        
        # Remove markdown links but keep text
        response_text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', response_text)
        
        # Convert bullet points to spoken format
        response_text = re.sub(r'^\s*[•·▪▫◦‣⁃]\s*', 'First, ', response_text, flags=re.MULTILINE)
        response_text = re.sub(r'\n\s*[•·▪▫◦‣⁃]\s*', '. Next, ', response_text)
        
        # Convert numbered lists to spoken format
        response_text = re.sub(r'^\s*(\d+)\.\s*', r'Number \1: ', response_text, flags=re.MULTILINE)
        
        # Banking-specific voice optimizations
        banking_voice_replacements = {
            'ATM': 'A T M',
            'PIN': 'P I N',
            'API': 'A P I',
            'SMS': 'S M S',
            'USD': 'U S Dollars',
            'EUR': 'Euros',
            'GBP': 'British Pounds',
            'CEO': 'C E O',
            'CFO': 'C F O',
            'KYC': 'Know Your Customer',
            'AML': 'Anti Money Laundering',
            'SWIFT': 'Swift',
            'IBAN': 'I B A N',
            '24/7': 'twenty four seven',
            '24x7': 'twenty four by seven',
            'Q1': 'first quarter',
            'Q2': 'second quarter',
            'Q3': 'third quarter',
            'Q4': 'fourth quarter'
        }
        
        for abbrev, spoken_form in banking_voice_replacements.items():
            response_text = re.sub(r'\b' + re.escape(abbrev) + r'\b', spoken_form, response_text, flags=re.IGNORECASE)
        
        # Add conversational elements for voice
        if response_text and not response_text.endswith('.'):
            response_text += '.'
        
        # Add voice-friendly transitions
        if 'How can I help' in response_text or 'What can I do' in response_text:
            response_text = response_text.replace('How can I help', 'How may I assist')
        
        # Clean up extra whitespace
        response_text = re.sub(r'\s+', ' ', response_text).strip()
        
        return response_text

    def get_response_with_voice_optimization(self, user_input: str, user_id: str = None, 
                                           conversation_id: str = None, session_id: str = None,
                                           is_voice_input: bool = False) -> Dict:
        """
        Get chatbot response with voice optimization
        
        Args:
            user_input: The user's message
            user_id: User identifier
            conversation_id: Conversation identifier
            session_id: Session identifier
            is_voice_input: Whether input was from voice recognition
            
        Returns:
            Dict with response and voice optimization flags
        """
        # Get standard response
        response = self.process_user_message(user_input, user_id, conversation_id, session_id)
        
        if response['success']:
            # Optimize response for voice if needed
            if is_voice_input:
                original_message = response['message']
                optimized_message = self.optimize_response_for_voice(original_message, is_voice_input)
                
                response.update({
                    'message': optimized_message,
                    'original_message': original_message,
                    'is_voice_optimized': True,
                    'voice_ready': True
                })
            else:
                response.update({
                    'is_voice_optimized': False,
                    'voice_ready': False
                })
        
        return response

    def create_voice_friendly_greeting(self) -> str:
        """Create a voice-friendly greeting message"""
        greetings = [
            "Hello! Welcome to Amantin Kasei Banking. I'm your virtual assistant, ready to help with all your banking needs. How may I assist you today?",
            "Good day! This is your Amantin Kasei Banking assistant. I'm here to help with account inquiries, transactions, loans, and more. What can I do for you?",
            "Welcome to Amantin Kasei Banking services. I'm your A I assistant, available to help with your financial questions and banking needs. How can I help you today?",
            "Hello and welcome! I'm your Amantin Kasei Banking virtual assistant. Whether you need account information, loan details, or general banking help, I'm here for you. What would you like to know?"
        ]
        
        import random
        return random.choice(greetings)

