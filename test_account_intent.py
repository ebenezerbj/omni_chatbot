#!/usr/bin/env python3
"""
Test the chatbot's response to account opening requirements question
"""

import sys
import os

# Add the project root directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.nlp_service import NLPService
from app.services.chatbot_service import ChatbotService
import json

def test_account_opening_intent():
    """Test that account opening questions are properly detected"""
    nlp_service = NLPService()
    
    test_queries = [
        "what are the requirements to open an account?",
        "how can I create an account",
        "what do I need to open a new account?",
        "account opening requirements",
        "documents needed for account"
    ]
    
    print("=" * 70)
    print("TESTING ACCOUNT OPENING INTENT DETECTION")
    print("=" * 70)
    
    for query in test_queries:
        print(f"\n🔍 Testing: '{query}'")
        
        # Test intent detection
        analysis = nlp_service.analyze_user_message(query, {})
        intent = analysis.get('intent')
        confidence = analysis.get('confidence', 0)
        
        print(f"   Intent: {intent}")
        print(f"   Confidence: {confidence:.2f}")
        
        if intent == 'account_opening':
            print("   ✅ CORRECT - Account opening intent detected")
        else:
            print("   ❌ INCORRECT - Expected 'account_opening' intent")

if __name__ == "__main__":
    test_account_opening_intent()
