"""
Hybrid AI Processing Manager
Decides when to use OpenAI vs traditional NLP for optimal performance and cost
"""

import logging
from typing import Dict, List, Optional
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

class HybridProcessingManager:
    """
    Manages the decision logic for when to use OpenAI vs traditional processing
    Optimizes for accuracy, cost, and performance
    """
    
    def __init__(self):
        # Cost tracking (approximate tokens per request type)
        self.cost_estimates = {
            'intent_analysis': 100,  # tokens
            'response_generation': 300,  # tokens
            'financial_advice': 500,  # tokens
        }
        
        # Performance thresholds
        self.confidence_thresholds = {
            'intent_analysis': 0.7,  # Use OpenAI if confidence < 70%
            'response_generation': 0.8,  # Use OpenAI if confidence < 80%
        }
        
        # Daily usage tracking
        self.daily_usage = {
            'openai_requests': 0,
            'total_tokens': 0,
            'date': datetime.now().date()
        }
        
        # Usage limits
        self.usage_limits = {
            'daily_requests': 1000,  # Max OpenAI requests per day
            'daily_tokens': 50000,   # Max tokens per day
            'cost_threshold': 10.00  # Max daily cost in USD
        }
    
    def should_use_openai_for_intent(self, message: str, traditional_analysis: Dict) -> bool:
        """
        Decide whether to use OpenAI for intent analysis
        
        Args:
            message: User's message
            traditional_analysis: Results from pattern-based analysis
            
        Returns:
            Boolean indicating whether to use OpenAI
        """
        # Check usage limits first
        if not self._check_usage_limits('intent_analysis'):
            logger.info("OpenAI usage limits reached, using traditional analysis")
            return False
        
        # Reasons to use OpenAI
        reasons = []
        
        # Low confidence in traditional analysis
        confidence = traditional_analysis.get('intent_confidence', 1.0)
        if confidence < self.confidence_thresholds['intent_analysis']:
            reasons.append(f"low_confidence_{confidence}")
        
        # Unknown intent
        if traditional_analysis.get('intent') == 'unknown':
            reasons.append("unknown_intent")
        
        # Complex query indicators
        if self._is_complex_query(message):
            reasons.append("complex_query")
        
        # Negative sentiment requiring empathy
        if traditional_analysis.get('sentiment') == 'negative':
            reasons.append("negative_sentiment")
        
        # Financial advice queries
        financial_intents = ['loan_inquiry', 'investment_inquiry', 'financial_planning']
        if traditional_analysis.get('intent') in financial_intents:
            reasons.append("financial_advice")
        
        # Multiple entities requiring complex parsing
        if len(traditional_analysis.get('entities', {})) > 3:
            reasons.append("multiple_entities")
        
        use_openai = len(reasons) > 0
        
        if use_openai:
            logger.info(f"Using OpenAI for intent analysis. Reasons: {', '.join(reasons)}")
            self._track_usage('intent_analysis')
        
        return use_openai
    
    def should_use_openai_for_response(self, intent: str, analysis: Dict, context: Dict) -> bool:
        """
        Decide whether to use OpenAI for response generation
        
        Args:
            intent: Detected intent
            analysis: Full message analysis
            context: Conversation context
            
        Returns:
            Boolean indicating whether to use OpenAI
        """
        # Check usage limits first
        if not self._check_usage_limits('response_generation'):
            logger.info("OpenAI usage limits reached, using traditional responses")
            return False
        
        reasons = []
        
        # Always use OpenAI for these intents (require nuanced responses)
        high_priority_intents = [
            'complaint', 'technical_support', 'financial_advice', 
            'loan_inquiry', 'investment_inquiry', 'unknown'
        ]
        if intent in high_priority_intents:
            reasons.append(f"priority_intent_{intent}")
        
        # Negative sentiment requiring empathy
        if analysis.get('sentiment') == 'negative':
            reasons.append("empathy_required")
        
        # High complexity conversation
        if analysis.get('complexity_score', 0) > 0.8:
            reasons.append("high_complexity")
        
        # Customer has had multiple interactions (personalization valuable)
        session_length = context.get('session_length', 0)
        if session_length > 5:
            reasons.append("extended_conversation")
        
        # Previous traditional responses were ineffective
        if self._has_ineffective_traditional_responses(context):
            reasons.append("traditional_ineffective")
        
        # VIP customer (if we have this data)
        if context.get('customer_tier') == 'premium':
            reasons.append("premium_customer")
        
        use_openai = len(reasons) > 0
        
        if use_openai:
            logger.info(f"Using OpenAI for response generation. Reasons: {', '.join(reasons)}")
            self._track_usage('response_generation')
        
        return use_openai
    
    def get_processing_strategy(self, message: str, analysis: Dict, context: Dict) -> Dict:
        """
        Get complete processing strategy for a message
        
        Returns:
            Dict with processing decisions and reasoning
        """
        strategy = {
            'use_openai_intent': False,
            'use_openai_response': False,
            'reasoning': [],
            'cost_estimate': 0,
            'fallback_plan': 'traditional'
        }
        
        # Intent analysis decision
        strategy['use_openai_intent'] = self.should_use_openai_for_intent(message, analysis)
        if strategy['use_openai_intent']:
            strategy['cost_estimate'] += self.cost_estimates['intent_analysis']
            strategy['reasoning'].append("OpenAI intent analysis for better accuracy")
        
        # Response generation decision
        intent = analysis.get('intent', 'unknown')
        strategy['use_openai_response'] = self.should_use_openai_for_response(intent, analysis, context)
        if strategy['use_openai_response']:
            strategy['cost_estimate'] += self.cost_estimates['response_generation']
            strategy['reasoning'].append("OpenAI response generation for better quality")
        
        # Special case: Financial advice always uses OpenAI if available
        if intent in ['loan_inquiry', 'investment_inquiry', 'financial_planning']:
            strategy['use_openai_response'] = True
            strategy['cost_estimate'] += self.cost_estimates['financial_advice']
            strategy['reasoning'].append("Financial advice requires OpenAI for compliance")
        
        return strategy
    
    def _is_complex_query(self, message: str) -> bool:
        """Check if message is complex and would benefit from OpenAI"""
        complexity_indicators = [
            len(message) > 100,  # Long messages
            message.count('?') > 1,  # Multiple questions
            any(word in message.lower() for word in [
                'because', 'however', 'although', 'meanwhile', 'furthermore'
            ]),  # Complex connectors
            message.count(',') > 3,  # Multiple clauses
            len(message.split()) > 20,  # More than 20 words
        ]
        
        return sum(complexity_indicators) >= 2
    
    def _check_usage_limits(self, request_type: str) -> bool:
        """Check if we're within usage limits"""
        # Reset daily counters if new day
        today = datetime.now().date()
        if self.daily_usage['date'] != today:
            self.daily_usage = {
                'openai_requests': 0,
                'total_tokens': 0,
                'date': today
            }
        
        # Check limits
        if self.daily_usage['openai_requests'] >= self.usage_limits['daily_requests']:
            return False
        
        estimated_tokens = self.cost_estimates.get(request_type, 200)
        if self.daily_usage['total_tokens'] + estimated_tokens >= self.usage_limits['daily_tokens']:
            return False
        
        # Estimated cost check (assuming $0.002 per 1K tokens for GPT-3.5-turbo)
        estimated_cost = (self.daily_usage['total_tokens'] + estimated_tokens) * 0.002 / 1000
        if estimated_cost >= self.usage_limits['cost_threshold']:
            return False
        
        return True
    
    def _track_usage(self, request_type: str):
        """Track OpenAI usage for cost management"""
        self.daily_usage['openai_requests'] += 1
        self.daily_usage['total_tokens'] += self.cost_estimates.get(request_type, 200)
    
    def _has_ineffective_traditional_responses(self, context: Dict) -> bool:
        """Check if traditional responses have been ineffective"""
        messages = context.get('messages', [])
        if len(messages) < 4:
            return False
        
        # Look for patterns indicating traditional responses aren't working
        recent_messages = messages[-4:]
        
        # Check for repeated similar questions
        user_messages = [msg for msg in recent_messages if msg.get('message_type') == 'user']
        if len(user_messages) >= 2:
            # Simple check for similar content
            last_two = user_messages[-2:]
            if len(last_two) == 2:
                msg1, msg2 = last_two[0]['content'], last_two[1]['content']
                # Basic similarity check
                common_words = set(msg1.lower().split()) & set(msg2.lower().split())
                if len(common_words) > len(msg1.split()) * 0.5:
                    return True
        
        # Check for escalation indicators
        escalation_phrases = ['speak to human', 'talk to agent', 'not helpful', 'doesn\'t work']
        for msg in user_messages:
            if any(phrase in msg['content'].lower() for phrase in escalation_phrases):
                return True
        
        return False
    
    def get_usage_stats(self) -> Dict:
        """Get current usage statistics"""
        return {
            'daily_usage': self.daily_usage.copy(),
            'limits': self.usage_limits.copy(),
            'remaining_requests': max(0, self.usage_limits['daily_requests'] - self.daily_usage['openai_requests']),
            'remaining_tokens': max(0, self.usage_limits['daily_tokens'] - self.daily_usage['total_tokens']),
            'estimated_cost': self.daily_usage['total_tokens'] * 0.002 / 1000
        }
    
    def adjust_limits(self, new_limits: Dict):
        """Adjust usage limits (for testing or scaling)"""
        self.usage_limits.update(new_limits)
        logger.info(f"Updated usage limits: {self.usage_limits}")
    
    def reset_daily_usage(self):
        """Reset daily usage counters (for testing)"""
        self.daily_usage = {
            'openai_requests': 0,
            'total_tokens': 0,
            'date': datetime.now().date()
        }
        logger.info("Daily usage counters reset")
