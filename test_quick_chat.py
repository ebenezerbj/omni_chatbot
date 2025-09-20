import requests
import json

# Test the chat functionality with a working conversation
session = requests.Session()

print("🔧 Testing Chat Messages After Fix...")

# Step 1: Start conversation first
print("🚀 Starting conversation...")
start_response = session.post(
    'http://localhost:5000/api/start_conversation',
    json={},
    headers={'Content-Type': 'application/json'}
)

if start_response.status_code == 200:
    start_data = start_response.json()
    conversation_id = start_data.get('conversation_id')
    print(f"✅ Conversation started: {conversation_id}")
    
    # Step 2: Send a test message
    print("💬 Sending message: 'Hello, I need help'...")
    chat_response = session.post(
        'http://localhost:5000/api/chat',
        json={
            'message': 'Hello, I need help',
            'conversation_id': conversation_id
        },
        headers={'Content-Type': 'application/json'}
    )
    
    if chat_response.status_code == 200:
        chat_data = chat_response.json()
        print(f"✅ Response: {json.dumps(chat_data, indent=2)}")
    else:
        print(f"❌ Chat failed: {chat_response.status_code}")
        print(chat_response.text)
else:
    print(f"❌ Start conversation failed: {start_response.status_code}")
