"""
OpenAI Service wrapper for the AI Customer Service Chatbot
Provides secure and efficient interaction with OpenAI's APIs
"""

import os
import json
import logging
from typing import Dict, List, Optional, Union
from flask import current_app
from config.config import Config
from app.services.banking_prompts import BankingPrompts
from app.services.simple_openai_client import SimpleOpenAIClient
from app.services.bank_knowledge_service import BankKnowledgeService

# Initialize logging
logger = logging.getLogger(__name__)

class OpenAIService:
    """
    Service class for interacting with OpenAI's API
    Handles chat completions, embeddings, and error management
    """
    
    def __init__(self):
        """Initialize OpenAI service with API key and configuration"""
        self.api_key = Config.OPENAI_API_KEY
        self.bank_knowledge = BankKnowledgeService()  # Add bank knowledge access
        if not self.api_key or self.api_key == 'your-openai-api-key-here':
            logger.warning("OpenAI API key not configured. Service will be disabled.")
            self.client = None
            self.enabled = False
        else:
            try:
                self.client = SimpleOpenAIClient(api_key=self.api_key)
                self.enabled = True
                logger.info("OpenAI service initialized successfully")
            except Exception as e:
                logger.error(f"Failed to initialize OpenAI client: {e}")
                self.client = None
                self.enabled = False
        
        # Default model configurations
        self.default_model = "gpt-3.5-turbo"
        self.advanced_model = "gpt-4"
        self.max_tokens = 500
        self.temperature = 0.7
        
    def is_enabled(self) -> bool:
        """Check if OpenAI service is available and enabled"""
        return self.enabled and self.client is not None
    
    def analyze_intent(self, message: str, context: Optional[Dict] = None) -> Dict:
        """
        Use OpenAI to analyze message intent when pattern matching fails
        
        Args:
            message: User's message text
            context: Optional conversation context
            
        Returns:
            Dict containing intent analysis results
        """
        if not self.is_enabled():
            return {
                'intent': 'unknown',
                'confidence': 0.0,
                'entities': {},
                'sentiment': 'neutral',
                'error': 'OpenAI service not available'
            }
        
        try:
            # Build context-aware prompt
            system_prompt = self._build_intent_analysis_prompt()
            user_prompt = self._build_user_intent_prompt(message, context)
            
            response = self.client.chat_completions_create(
                model=self.default_model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=300,
                temperature=0.3,  # Lower temperature for more consistent intent analysis
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            
            # Validate and normalize response
            return self._normalize_intent_response(result)
            
        except Exception as e:
            logger.error(f"Error analyzing intent with OpenAI: {e}")
            return {
                'intent': 'unknown',
                'confidence': 0.0,
                'entities': {},
                'sentiment': 'neutral',
                'error': str(e)
            }
    
    def generate_response(self, intent: str, entities: Dict, customer_data: Dict, 
                         conversation_history: List[Dict] = None) -> Dict:
        """
        Generate personalized response using OpenAI
        
        Args:
            intent: Detected intent
            entities: Extracted entities
            customer_data: Customer information and context
            conversation_history: Previous conversation messages
            
        Returns:
            Dict containing generated response and suggestions
        """
        if not self.is_enabled():
            return {
                'message': 'I apologize, but I\'m experiencing technical difficulties. Please try again later.',
                'quick_replies': ['Contact Support', 'Try Again'],
                'suggestions': [],
                'error': 'OpenAI service not available'
            }
        
        try:
            system_prompt = self._build_response_generation_prompt(customer_data)
            user_prompt = self._build_user_response_prompt(intent, entities, conversation_history)
            
            response = self.client.chat_completions_create(
                model=self.default_model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            
            # Validate and normalize response
            return self._normalize_response_generation(result)
            
        except Exception as e:
            logger.error(f"Error generating response with OpenAI: {e}")
            return {
                'message': 'I apologize, but I\'m having trouble generating a response right now. How else can I help you?',
                'quick_replies': ['Show Balance', 'Account Help', 'Contact Support'],
                'suggestions': [],
                'error': str(e)
            }
    
    def _build_intent_analysis_prompt(self) -> str:
        """Build system prompt for intent analysis"""
        return BankingPrompts.INTENT_ANALYSIS_SYSTEM

    def _build_user_intent_prompt(self, message: str, context: Optional[Dict] = None) -> str:
        """Build user prompt for intent analysis"""
        context_str = ""
        if context:
            context_str = f"\n\nConversation Context:\n{json.dumps(context, indent=2)}"
        
        return f"""Analyze this customer message:

Message: "{message}"{context_str}

Provide your analysis as a JSON object following the specified format."""

    def _build_response_generation_prompt(self, customer_data: Dict) -> str:
        """Build system prompt for response generation"""
        authenticated = customer_data.get('authenticated', False)
        customer_name = customer_data.get('name', 'valued customer')
        
        base_prompt = BankingPrompts.RESPONSE_GENERATION_SYSTEM
        
        # Add customer-specific context
        context_addition = f"""

Current Customer Context:
- Authenticated: {authenticated}
- Name: {customer_name}
- Customer Data Available: {len(customer_data) > 2}
- Session Messages: {customer_data.get('session_length', 0)}

Adapt your response style and available actions based on the customer's authentication status and conversation context."""

        return base_prompt + context_addition

    def _build_user_response_prompt(self, intent: str, entities: Dict, 
                                   conversation_history: List[Dict] = None) -> str:
        """Build user prompt for response generation"""
        history_str = ""
        if conversation_history:
            history_str = f"\n\nRecent Conversation:\n{json.dumps(conversation_history[-3:], indent=2)}"
        
        return f"""Generate an appropriate response for this customer interaction:

Intent: {intent}
Entities: {json.dumps(entities, indent=2)}{history_str}

Provide your response as a JSON object following the specified format."""

    def _normalize_intent_response(self, result: Dict) -> Dict:
        """Normalize and validate intent analysis response"""
        return {
            'intent': result.get('intent', 'unknown'),
            'confidence': max(0.0, min(1.0, float(result.get('confidence', 0.5)))),
            'entities': result.get('entities', {}),
            'sentiment': result.get('sentiment', 'neutral'),
            'urgency': result.get('urgency', 'low'),
            'source': 'openai'
        }
    
    def _normalize_response_generation(self, result: Dict) -> Dict:
        """Normalize and validate response generation"""
        return {
            'message': result.get('message', 'I\'m here to help. What can I do for you?'),
            'quick_replies': result.get('quick_replies', [])[:4],  # Limit to 4 buttons
            'suggestions': result.get('suggestions', [])[:3],  # Limit to 3 suggestions
            'requires_authentication': result.get('requires_authentication', False),
            'escalate_to_human': result.get('escalate_to_human', False),
            'source': 'openai'
        }
    
    def get_financial_advice(self, customer_data: Dict, query: str) -> Dict:
        """
        Generate financial advice and insights using OpenAI
        
        Args:
            customer_data: Customer financial information
            query: Specific financial question or topic
            
        Returns:
            Dict containing financial advice and recommendations
        """
        if not self.is_enabled():
            return {
                'advice': 'Financial advisory service is currently unavailable.',
                'recommendations': [],
                'error': 'OpenAI service not available'
            }
        
        try:
            system_prompt = BankingPrompts.FINANCIAL_ADVICE_SYSTEM

            user_prompt = f"""Customer Query: "{query}"

Customer Context (anonymized):
- Has account information available: {bool(customer_data.get('account_balance'))}
- Asking about: {query}

Provide helpful educational financial guidance following compliance requirements."""

            response = self.client.chat_completions_create(
                model=self.default_model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=600,
                temperature=0.5,
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            
            return {
                'advice': result.get('advice', 'I recommend speaking with a financial advisor for personalized guidance.'),
                'recommendations': result.get('recommendations', []),
                'disclaimer': result.get('disclaimer', 'This is educational information only, not financial advice.'),
                'next_steps': result.get('next_steps', []),
                'educational_resources': result.get('educational_resources', []),
                'source': 'openai'
            }
            
        except Exception as e:
            logger.error(f"Error generating financial advice: {e}")
            return {
                'advice': 'I recommend speaking with one of our financial advisors for personalized guidance.',
                'recommendations': ['Schedule advisor consultation', 'Review account statements', 'Consider your financial goals'],
                'disclaimer': 'Please consult with a licensed financial advisor.',
                'next_steps': ['Contact our financial advisory team'],
                'error': str(e)
            }
