#!/usr/bin/env python3
"""
Debug intent patterns to see why account_opening isn't being detected
"""

import sys
import os
import re

# Add the project root directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.nlp_service import NLPService

def debug_patterns():
    """Debug why account opening patterns aren't matching"""
    print("🔍 DEBUG: Intent Pattern Matching")
    print("=" * 50)
    
    nlp_service = NLPService()
    
    # Show account_opening patterns
    patterns = nlp_service.intent_patterns.get('account_opening', [])
    print(f"Account Opening Patterns ({len(patterns)}):")
    for i, pattern in enumerate(patterns):
        print(f"  {i+1}: {pattern}")
    
    # Test each pattern against our queries
    test_queries = [
        "what are the requirements to open an account?",
        "how can I create an account?", 
        "open new account",
        "account opening requirements"
    ]
    
    print(f"\n🧪 Testing {len(test_queries)} queries against patterns:")
    
    for query in test_queries:
        print(f"\n🔍 Query: '{query}'")
        text_lower = query.lower()
        
        # Test each account_opening pattern
        for i, pattern in enumerate(patterns):
            try:
                matches = re.findall(pattern, text_lower)
                match_count = len(matches)
                
                if match_count > 0:
                    print(f"  ✅ Pattern {i+1} matched {match_count} times: {matches}")
                else:
                    print(f"  ❌ Pattern {i+1} no match")
            except re.error as e:
                print(f"  ⚠️ Pattern {i+1} regex error: {e}")
        
        # Test account_help patterns too for comparison
        account_help_patterns = nlp_service.intent_patterns.get('account_help', [])
        print(f"  📋 account_help patterns:")
        for i, pattern in enumerate(account_help_patterns):
            try:
                matches = re.findall(pattern, text_lower)
                if matches:
                    print(f"    ✅ account_help pattern {i+1} matched: {matches}")
            except:
                pass

if __name__ == "__main__":
    debug_patterns()
