#!/usr/bin/env python3
"""
Debug intent scoring to see exact scores for each intent
"""

import sys
import os
import re

# Add the project root directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.nlp_service import NLPService

def debug_scoring():
    """Debug intent scoring to see why wrong intent is selected"""
    print("🔍 DEBUG: Intent Scoring")
    print("=" * 40)
    
    nlp_service = NLPService()
    
    test_queries = [
        "what are the requirements to open an account?",
        "how can I create an account?",
    ]
    
    for query in test_queries:
        print(f"\n🔍 Query: '{query}'")
        text_lower = query.lower()
        intent_scores = {}
        
        # Calculate scores for all intents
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
        
        # Show all scores
        print("  📊 Intent Scores:")
        for intent, score in sorted(intent_scores.items(), key=lambda x: x[1], reverse=True):
            print(f"    {intent}: {score}")
        
        # Show what would be selected
        if intent_scores:
            best_intent = max(intent_scores.items(), key=lambda x: x[1])[0]
            print(f"  🎯 Selected: {best_intent}")
        else:
            print(f"  🎯 Selected: fallback")

if __name__ == "__main__":
    debug_scoring()
