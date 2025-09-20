#!/usr/bin/env python3
"""
Test the synchronized chatbot response with available data
"""

import sys
import os

# Add the project root directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.nlp_service import NLPService
from app.services.chatbot_service import ChatbotService

def test_synchronized_response():
    """Test chatbot response with synchronized data"""
    print("=" * 70)
    print("TESTING SYNCHRONIZED CHATBOT RESPONSES")
    print("=" * 70)
    
    try:
        # Initialize services
        print("\n🤖 Initializing chatbot and NLP services...")
        nlp_service = NLPService()
        chatbot_service = ChatbotService()
        
        # Test queries related to account opening
        test_queries = [
            "what are the requirements to open an account?",
            "how can I create an account?",
            "what do I need to open a new account?",
            "account opening requirements",
            "susu account requirements"
        ]
        
        print(f"\n📝 Testing {len(test_queries)} account-related queries...")
        
        for i, query in enumerate(test_queries, 1):
            print(f"\n{'='*20} Query {i} {'='*20}")
            print(f"🔍 Input: '{query}'")
            
            # Test NLP analysis
            analysis = nlp_service.analyze_message(query, {})
            intent = analysis.get('intent')
            confidence = analysis.get('intent_confidence', analysis.get('confidence', 0))
            
            print(f"🧠 Intent: {intent} (confidence: {confidence:.2f})")
            
            # Test knowledge base search
            kb_result = chatbot_service._search_knowledge_base(query, intent, [])
            
            if kb_result:
                response_content = kb_result.get('content', '')
                response_confidence = kb_result.get('confidence', 0)
                response_category = kb_result.get('category', 'unknown')
                
                print(f"📊 Response generated: {len(response_content)} characters")
                print(f"🎯 Confidence: {response_confidence:.2f}")
                print(f"📁 Category: {response_category}")
                
                # Show a preview of the response
                if len(response_content) > 300:
                    preview = response_content[:300] + "..."
                else:
                    preview = response_content
                    
                print(f"📄 Response preview:\n{preview}")
            else:
                print("❌ No specific response generated - using fallback")
                
                # Test fallback response generation
                fallback_response = chatbot_service._generate_intent_response(intent, [], {}, 'neutral')
                print(f"🔄 Fallback response:\n{fallback_response}")
        
        print("\n" + "=" * 70)
        print("✅ TESTING COMPLETE")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_synchronized_response()
