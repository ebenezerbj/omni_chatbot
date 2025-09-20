#!/usr/bin/env python3
"""
Debug specific query that's still failing
"""

import sys
import os
import re

# Add the project root directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.nlp_service import NLPService

def debug_specific():
    """Debug the specific failing query"""
    print("🔍 DEBUG: 'open new account'")
    print("=" * 30)
    
    nlp_service = NLPService()
    
    query = "open new account"
    text_lower = query.lower()
    
    # Check all intent scores
    intent_scores = {}
    for intent, patterns in nlp_service.intent_patterns.items():
        score = 0
        for pattern in patterns:
            try:
                matches = len(re.findall(pattern, text_lower))
                score += matches
            except:
                pass
        
        if score > 0:
            intent_scores[intent] = score
    
    print("Intent Scores:")
    for intent, score in sorted(intent_scores.items(), key=lambda x: x[1], reverse=True):
        confidence = nlp_service._calculate_intent_confidence(query, intent)
        print(f"  {intent}: {score} matches, confidence: {confidence}")
    
    # Test the actual analysis
    print(f"\nActual analysis result:")
    analysis = nlp_service.analyze_message(query, {})
    print(f"  Intent: {analysis.get('intent')}")
    print(f"  Confidence: {analysis.get('intent_confidence')}")

if __name__ == "__main__":
    debug_specific()
