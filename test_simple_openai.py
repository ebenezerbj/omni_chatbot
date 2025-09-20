"""
Simple OpenAI integration test
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("🔑 Testing OpenAI API Key Configuration")
print("=" * 50)

api_key = os.getenv('OPENAI_API_KEY')
if api_key and api_key != 'your-openai-api-key-here':
    print(f"✅ API Key loaded: {api_key[:20]}...")
    
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        print("✅ OpenAI client initialized successfully")
        
        # Test a simple API call
        print("🔄 Testing API connection...")
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Say hello in exactly 5 words."}
            ],
            max_tokens=20
        )
        
        result = response.choices[0].message.content
        print(f"✅ API Test Response: {result}")
        print("🎉 OpenAI integration is working perfectly!")
        
    except Exception as e:
        print(f"❌ OpenAI integration failed: {e}")
        
else:
    print("❌ API Key not configured properly")

print("\n🚀 Now testing the chatbot integration...")

# Test our services
try:
    from config.config import Config
    from app.services.openai_service import OpenAIService
    
    print(f"✅ Config API Key: {Config.OPENAI_API_KEY[:20] if Config.OPENAI_API_KEY else 'None'}...")
    
    openai_service = OpenAIService()
    print(f"✅ OpenAI Service Enabled: {openai_service.is_enabled()}")
    
    if openai_service.is_enabled():
        # Test intent analysis
        test_result = openai_service.analyze_intent("I'm frustrated with my account login issues")
        print(f"✅ Intent Analysis: {test_result.get('intent')} (confidence: {test_result.get('confidence')})")
        
        # Test response generation  
        customer_data = {'authenticated': False, 'name': 'Test Customer'}
        response_result = openai_service.generate_response('complaint', {}, customer_data)
        print(f"✅ Response Generated: {len(response_result.get('message', ''))} chars")
        print(f"   Quick Replies: {response_result.get('quick_replies', [])}")
        
        print("🎉 ALL SYSTEMS READY! OpenAI integration is fully functional!")
    
except Exception as e:
    print(f"❌ Service integration error: {e}")
    import traceback
    traceback.print_exc()
