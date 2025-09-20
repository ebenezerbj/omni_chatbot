#!/usr/bin/env python3
"""
Simple test script to test the chat API endpoint
"""
import requests

def test_chat_api():
    base_url = "http://127.0.0.1:5000"
    session = requests.Session()
    
    print("🧪 Testing AI Chatbot API...")
    
    # Step 1: Load the main page to establish session
    print("📄 Loading main page to establish session...")
    response = session.get(f"{base_url}/")
    if response.status_code == 200:
        print("✅ Main page loaded successfully")
    else:
        print(f"❌ Failed to load main page: {response.status_code}")
        return
    
    # Step 2: Start a conversation
    print("🚀 Starting conversation...")
    response = session.post(f"{base_url}/api/start_conversation", json={})
    if response.status_code == 200:
        data = response.json()
        conversation_id = data.get('conversation_id')
        print(f"✅ Conversation started: {conversation_id}")
        print(f"💬 Welcome message: {data.get('welcome_message', 'N/A')}")
    else:
        print(f"❌ Failed to start conversation: {response.status_code}")
        print(f"Response: {response.text}")
        return
    
    # Step 3: Send a test message
    print("💬 Sending test message...")
    test_message = "Hello, I need help!"
    response = session.post(f"{base_url}/api/chat", json={
        'message': test_message,
        'conversation_id': conversation_id
    })
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Chat response received:")
        print(f"   Bot message: {data.get('message', 'N/A')}")
        print(f"   Response time: {data.get('response_time', 'N/A')}s")
    else:
        print(f"❌ Chat failed: {response.status_code}")
        print(f"Response: {response.text}")

if __name__ == "__main__":
    test_chat_api()
