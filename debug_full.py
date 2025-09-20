#!/usr/bin/env python3
"""
Full debug of the analyze_message process
"""

import sys
import os

# Add the project root directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.nlp_service import NLPService

def full_debug():
    """Debug the entire analyze_message process"""
    print("🔍 FULL DEBUG: analyze_message")
    print("=" * 50)
    
    nlp_service = NLPService()
    
    query = "what are the requirements to open an account?"
    print(f"🔍 Query: '{query}'")
    
    # Step by step debugging
    print("\n📋 Step 1: Intent Recognition")
    intent = nlp_service._recognize_intent(query)
    print(f"   Intent: {intent}")
    
    print("\n📋 Step 2: Intent Confidence")
    confidence = nlp_service._calculate_intent_confidence(query, intent)
    print(f"   Confidence: {confidence}")
    
    print("\n📋 Step 3: Full Analysis")
    try:
        analysis = nlp_service.analyze_message(query, {})
        print("   Full analysis result:")
        for key, value in analysis.items():
            if key != 'entities':  # Skip entities for brevity
                print(f"     {key}: {value}")
    except Exception as e:
        print(f"   Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    full_debug()
