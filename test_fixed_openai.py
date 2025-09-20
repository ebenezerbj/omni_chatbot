from app.services.openai_service import OpenAIService
import os
from dotenv import load_dotenv

load_dotenv()

print("🤖 Testing Updated OpenAI Service")
print("=" * 40)

service = OpenAIService()
print('Service enabled:', service.is_enabled())

if service.is_enabled():
    print("\n🔄 Testing intent analysis...")
    result = service.analyze_intent('I am very frustrated with my banking service and need help')
    print('Intent:', result.get('intent'))
    print('Confidence:', result.get('confidence'))
    print('Sentiment:', result.get('sentiment'))
    
    print("\n🔄 Testing response generation...")
    customer_data = {
        'authenticated': False,
        'name': 'Test Customer',
        'session_length': 2
    }
    
    response = service.generate_response(
        intent='complaint',
        entities={},
        customer_data=customer_data
    )
    
    print('Response message length:', len(response.get('message', '')))
    print('Quick replies:', response.get('quick_replies', []))
    
    print("\n🎉 OpenAI integration working!")
else:
    print("❌ Service not enabled")
