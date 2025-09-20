#!/usr/bin/env python3
"""
Debug the pattern matching order and selection
"""

import sys
import os
import re

# Add the project root directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.nlp_service import NLPService

def debug_pattern_order():
    """Debug pattern matching order"""
    print("🔍 DEBUG: Pattern Matching Order")
    print("=" * 40)
    
    nlp_service = NLPService()
    query = "open new account"
    text_lower = query.lower()
    
    print(f"Query: '{query}'")
    print(f"Lowercase: '{text_lower}'")
    
    # Simulate the _recognize_intent logic step by step
    intent_scores = {}
    
    print(f"\nChecking each intent:")
    for intent, patterns in nlp_service.intent_patterns.items():
        score = 0
        print(f"\n🔍 {intent}:")
        for i, pattern in enumerate(patterns):
            try:
                matches = re.findall(pattern, text_lower)
                match_count = len(matches)
                score += match_count
                if match_count > 0:
                    print(f"   ✅ Pattern {i+1}: '{pattern}' → {matches}")
                else:
                    print(f"   ❌ Pattern {i+1}: '{pattern}' → no match")
            except re.error as e:
                print(f"   ⚠️ Pattern {i+1}: '{pattern}' → regex error: {e}")
        
        if score > 0:
            intent_scores[intent] = score
            print(f"   📊 Total score: {score}")
    
    print(f"\n🎯 Final intent_scores: {intent_scores}")
    
    if intent_scores:
        best_intent = max(intent_scores.items(), key=lambda x: x[1])[0]
        print(f"🏆 Selected intent: {best_intent}")
    else:
        print("🔄 No matches, going to fallback")

if __name__ == "__main__":
    debug_pattern_order()
