import requests

# Create a session to maintain cookies
session = requests.Session()

print("🔧 Testing Chat Interface End-to-End...")

# Step 1: Load main page to establish session
print("📄 Loading main page...")
main_response = session.get('http://localhost:5000/')
if main_response.status_code == 200:
    print("✅ Main page loaded successfully")
else:
    print(f"❌ Failed to load main page: {main_response.status_code}")
    exit(1)

# Step 2: Start conversation
print("🚀 Starting conversation...")
start_response = session.post(
    'http://localhost:5000/api/start_conversation',
    json={},
    headers={'Content-Type': 'application/json'}
)

if start_response.status_code == 200:
    start_data = start_response.json()
    if start_data.get('success'):
        conversation_id = start_data.get('conversation_id')
        print(f"✅ Conversation started: {conversation_id}")
        print(f"💬 Welcome message: {start_data.get('welcome_message', 'No welcome message')}")
    else:
        print(f"❌ Failed to start conversation: {start_data}")
        exit(1)
else:
    print(f"❌ Start conversation API failed: {start_response.status_code}")
    print(start_response.text)
    exit(1)

# Step 3: Send a message
print("💬 Sending test message...")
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
    if chat_data.get('success'):
        print(f"✅ Chat response received:")
        print(f"   Bot message: {chat_data.get('message', 'No message')}")
        print(f"   Intent: {chat_data.get('intent', 'Unknown')}")
        print(f"   Confidence: {chat_data.get('confidence', 'Unknown')}")
    else:
        print(f"❌ Chat failed: {chat_data}")
else:
    print(f"❌ Chat API failed: {chat_response.status_code}")
    print(chat_response.text)

print("🔧 Test completed!")
