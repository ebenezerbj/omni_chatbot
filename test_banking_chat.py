import requests

# Test the banking-focused chatbot
session = requests.Session()

print("🏦 Testing SecureBank AI Assistant...")

# Start conversation
start_response = session.post(
    'http://localhost:5000/api/start_conversation',
    json={},
    headers={'Content-Type': 'application/json'}
)

if start_response.status_code == 200:
    start_data = start_response.json()
    conversation_id = start_data.get('conversation_id')
    print(f"✅ Connected to SecureBank Assistant")
    print(f"💬 Welcome: {start_data.get('welcome_message', 'Connected!')}")
    
    # Test banking-specific queries
    test_messages = [
        "What's my account balance?",
        "I need help with a loan",
        "Show me my recent transactions",
        "I want to apply for a credit card",
        "There's an unauthorized charge on my account"
    ]
    
    for message in test_messages:
        print(f"\n📤 User: {message}")
        
        chat_response = session.post(
            'http://localhost:5000/api/chat',
            json={
                'message': message,
                'conversation_id': conversation_id
            },
            headers={'Content-Type': 'application/json'}
        )
        
        if chat_response.status_code == 200:
            chat_data = chat_response.json()
            if chat_data.get('success'):
                print(f"🏦 SecureBank: {chat_data.get('message')}")
                print(f"   Intent: {chat_data.get('intent')} | Confidence: {chat_data.get('confidence')}")
                if chat_data.get('quick_replies'):
                    print(f"   Quick replies: {', '.join(chat_data.get('quick_replies', []))}")
            else:
                print(f"❌ Error: {chat_data.get('message')}")
        else:
            print(f"❌ API Error: {chat_response.status_code}")
            
else:
    print(f"❌ Failed to connect: {start_response.status_code}")

print("\n🏦 Banking assistant test completed!")
