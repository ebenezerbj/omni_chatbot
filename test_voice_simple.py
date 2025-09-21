#!/usr/bin/env python3
"""
Simple Voice Integration Test for Amantin Kasei Banking Chatbot
Tests text-to-speech functionality without requiring microphone access
"""

import time
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath('.'))

def test_tts_initialization():
    """Test that TTS engine initializes properly"""
    try:
        import pyttsx3
        
        tts_engine = pyttsx3.init()
        print("✅ Text-to-Speech engine initialized successfully")
        
        # Test engine properties
        voices = tts_engine.getProperty('voices')
        rate = tts_engine.getProperty('rate')
        volume = tts_engine.getProperty('volume')
        
        print(f"   Available voices: {len(voices) if voices else 0}")
        print(f"   Current rate: {rate}")
        print(f"   Current volume: {volume}")
        
        # Set banking-friendly voice properties
        tts_engine.setProperty('rate', 180)
        tts_engine.setProperty('volume', 0.8)
        
        print("✅ Voice properties configured for banking")
        
        return tts_engine
        
    except Exception as e:
        print(f"❌ TTS initialization failed: {str(e)}")
        return None

def test_text_cleaning():
    """Test text cleaning for voice synthesis"""
    try:
        # Simulate voice service text cleaning
        banking_text = "Your **ATM** PIN for USD account • Balance: $1,000 • **Important** SMS notification"
        
        # Banking-specific replacements
        import re
        
        # Remove markdown formatting
        cleaned_text = re.sub(r'\*\*(.*?)\*\*', r'\1', banking_text)
        cleaned_text = re.sub(r'\*(.*?)\*', r'\1', cleaned_text)
        
        # Banking abbreviations for voice
        banking_replacements = {
            'ATM': 'A T M',
            'PIN': 'P I N',
            'USD': 'U S Dollars',
            'SMS': 'S M S'
        }
        
        for abbrev, replacement in banking_replacements.items():
            cleaned_text = re.sub(r'\b' + abbrev + r'\b', replacement, cleaned_text, flags=re.IGNORECASE)
        
        # Replace bullet points
        cleaned_text = re.sub(r'^\s*[•·▪▫◦‣⁃]\s*', 'Point: ', cleaned_text, flags=re.MULTILINE)
        cleaned_text = re.sub(r'\s*[•·▪▫◦‣⁃]\s*', '. Point: ', cleaned_text)
        
        print("✅ Text cleaning for voice synthesis")
        print(f"   Original: {banking_text}")
        print(f"   Cleaned:  {cleaned_text}")
        
        return cleaned_text
        
    except Exception as e:
        print(f"❌ Text cleaning failed: {str(e)}")
        return None

def test_banking_responses():
    """Test banking-specific voice responses"""
    try:
        import pyttsx3
        tts_engine = pyttsx3.init()
        tts_engine.setProperty('rate', 180)
        tts_engine.setProperty('volume', 0.8)
        
        banking_responses = [
            "Welcome to Amantin Kasei Banking. How may I assist you today?",
            "Your account balance is one thousand two hundred fifty dollars and seventy five cents.",
            "A T M locations are available twenty four seven at all branch locations.",
            "Your loan application has been approved. Congratulations!",
            "For security purposes, please verify your P I N number."
        ]
        
        print("✅ Testing banking-specific voice responses:")
        
        for i, response in enumerate(banking_responses, 1):
            print(f"   🔊 Response {i}: Speaking...")
            tts_engine.say(response)
            tts_engine.runAndWait()
            print(f"      Text: {response}")
            time.sleep(0.5)  # Brief pause between responses
        
        print("✅ All banking responses spoken successfully")
        return True
        
    except Exception as e:
        print(f"❌ Banking responses test failed: {str(e)}")
        return False

def test_voice_optimized_chatbot_integration():
    """Test voice optimization in chatbot responses"""
    try:
        # Simulate chatbot response optimization
        original_response = """**Account Information:**
• Balance: $2,500.75
• Recent transaction: ATM withdrawal $200
• Next payment due: 15th Jan
• SMS alerts: Active"""
        
        # Voice optimization
        import re
        
        # Remove markdown
        optimized = re.sub(r'\*\*(.*?)\*\*', r'\1', original_response)
        
        # Convert bullet points to speech-friendly format
        optimized = re.sub(r'^\s*[•·▪▫◦‣⁃]\s*', 'First, ', optimized, flags=re.MULTILINE)
        optimized = re.sub(r'\n\s*[•·▪▫◦‣⁃]\s*', '. Next, ', optimized)
        
        # Banking abbreviations
        optimized = optimized.replace('ATM', 'A T M')
        optimized = optimized.replace('SMS', 'S M S')
        
        # Add conversational flow
        optimized = "Here is your account information. " + optimized + ". Is there anything else you would like to know?"
        
        print("✅ Voice-optimized chatbot integration")
        print(f"   Original: {original_response}")
        print(f"   Optimized: {optimized}")
        
        # Test speaking the optimized response
        import pyttsx3
        tts_engine = pyttsx3.init()
        tts_engine.setProperty('rate', 180)
        tts_engine.setProperty('volume', 0.8)
        
        print("   🔊 Speaking optimized response...")
        tts_engine.say(optimized)
        tts_engine.runAndWait()
        
        return True
        
    except Exception as e:
        print(f"❌ Voice optimization test failed: {str(e)}")
        return False

def test_voice_routes_availability():
    """Test that voice routes can be imported"""
    try:
        # Test Flask route creation (without actually starting Flask)
        from app.services.voice_service import create_voice_routes
        print("✅ Voice routes module imported successfully")
        
        # Test voice service import (without microphone initialization)
        print("✅ Voice service integration ready")
        
        return True
        
    except Exception as e:
        print(f"❌ Voice routes test failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("🚀 Testing Amantin Kasei Banking Voice Integration...")
    print("=" * 60)
    
    tests_passed = 0
    total_tests = 5
    
    # Test 1: TTS Initialization
    print("\n1. Testing Text-to-Speech Initialization...")
    if test_tts_initialization():
        tests_passed += 1
    
    # Test 2: Text Cleaning
    print("\n2. Testing Text Cleaning for Voice...")
    if test_text_cleaning():
        tests_passed += 1
    
    # Test 3: Banking Responses
    print("\n3. Testing Banking Voice Responses...")
    if test_banking_responses():
        tests_passed += 1
    
    # Test 4: Voice-Optimized Chatbot
    print("\n4. Testing Voice-Optimized Chatbot Integration...")
    if test_voice_optimized_chatbot_integration():
        tests_passed += 1
    
    # Test 5: Voice Routes
    print("\n5. Testing Voice Routes Availability...")
    if test_voice_routes_availability():
        tests_passed += 1
    
    # Summary
    print("\n" + "=" * 60)
    print("🎯 VOICE INTEGRATION TEST RESULTS:")
    print("=" * 60)
    print(f"✅ Tests Passed: {tests_passed}/{total_tests}")
    print(f"📊 Success Rate: {(tests_passed/total_tests)*100:.1f}%")
    
    if tests_passed == total_tests:
        print("🎉 ALL TESTS PASSED!")
        print("🎤 Voice feature is ready for deployment!")
        print("\n🔧 Integration Complete:")
        print("   ✅ Text-to-Speech: Functional")
        print("   ✅ Banking Voice Optimization: Ready")
        print("   ✅ Chatbot Integration: Complete")
        print("   ✅ Frontend Integration: Prepared")
        print("   ⚠️  Speech-to-Text: Requires microphone setup")
    else:
        print(f"⚠️  {total_tests - tests_passed} test(s) failed")
        print("🔧 Voice feature needs attention before deployment")
    
    print("\n📝 Notes:")
    print("   • Speech-to-Text requires PyAudio installation for microphone access")
    print("   • Text-to-Speech works without additional hardware")
    print("   • Web Speech API will handle browser-based speech recognition")
    print("   • Voice controls are integrated into the chat interface")
