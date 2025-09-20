#!/usr/bin/env python3
"""
Quick test to verify chatbot is now properly synchronized
"""

import sys
import os

# Add the project root directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.nlp_service import NLPService

def quick_test():
    """Quick test of intent detection"""
    print("🧪 Quick Intent Detection Test")
    print("=" * 40)
    
    nlp_service = NLPService()
    
    # Test account opening patterns
    test_cases = [
        "what are the requirements to open an account?",
        "how can I create an account?",
        "open new account",
        "susu account requirements",
        "requirements to open account"
    ]
    
    for query in test_cases:
        try:
            analysis = nlp_service.analyze_message(query, {})
            intent = analysis.get('intent', 'unknown')
            confidence = analysis.get('intent_confidence', 0)
            
            status = "✅" if intent == 'account_opening' else "❌"
            print(f"{status} '{query}' → {intent} ({confidence:.2f})")
            
        except Exception as e:
            print(f"❌ Error with '{query}': {e}")

if __name__ == "__main__":
    quick_test()
