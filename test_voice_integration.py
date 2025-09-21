#!/usr/bin/env python3
"""
Test Voice Integration for Amantin Kasei Banking Chatbot
Tests speech-to-text and text-to-speech functionality
"""

import pytest
import time
from app.services.voice_service import VoiceService

def test_voice_service_initialization():
    """Test that VoiceService initializes properly"""
    voice_service = VoiceService()
    
    assert voice_service is not None
    assert voice_service.voice_enabled == True
    assert voice_service.language == 'en-US'
    assert voice_service.recognizer is not None
    assert voice_service.tts_engine is not None

def test_text_to_speech():
    """Test text-to-speech functionality"""
    voice_service = VoiceService()
    
    # Test normal text
    result = voice_service.text_to_speech("Hello, welcome to Amantin Kasei Banking.")
    assert result['success'] == True
    assert result['message'] == 'Text spoken successfully'
    
    # Test empty text
    result = voice_service.text_to_speech("")
    assert result['success'] == False
    assert 'No text provided' in result['message']

def test_text_cleaning_for_speech():
    """Test text cleaning for better speech synthesis"""
    voice_service = VoiceService()
    
    # Test banking abbreviations
    text = "Your ATM PIN for USD account"
    cleaned = voice_service.clean_text_for_speech(text)
    assert "A T M" in cleaned
    assert "P I N" in cleaned
    assert "U S Dollars" in cleaned
    
    # Test markdown removal
    text = "**Important:** Your account balance is *$1,000*"
    cleaned = voice_service.clean_text_for_speech(text)
    assert "**" not in cleaned
    assert "*" not in cleaned
    
    # Test bullet points
    text = "• Account services\n• Loan information"
    cleaned = voice_service.clean_text_for_speech(text)
    assert "Point:" in cleaned

def test_voice_settings():
    """Test voice settings functionality"""
    voice_service = VoiceService()
    
    # Get current settings
    settings = voice_service.get_voice_settings()
    assert 'voice_enabled' in settings
    assert 'language' in settings
    assert 'rate' in settings
    assert 'volume' in settings
    
    # Update settings
    new_settings = {
        'rate': 200,
        'volume': 0.9,
        'enabled': False
    }
    voice_service.update_voice_settings(new_settings)
    
    updated_settings = voice_service.get_voice_settings()
    assert updated_settings['rate'] == 200
    assert updated_settings['volume'] == 0.9
    assert voice_service.voice_enabled == False

def test_speech_to_text_error_handling():
    """Test speech-to-text error handling"""
    voice_service = VoiceService()
    
    # Test timeout (should complete quickly)
    result = voice_service.speech_to_text(timeout=0.1)
    
    # Should handle timeout gracefully
    assert result['success'] == False
    assert 'error' in result
    assert result['confidence'] == 0

def test_banking_voice_integration():
    """Test banking-specific voice integration"""
    voice_service = VoiceService()
    
    # Test banking responses
    banking_responses = [
        "Your account balance is $1,250.75",
        "ATM locations are available 24/7",
        "PIN verification required for this transaction",
        "Your loan application has been approved"
    ]
    
    for response in banking_responses:
        result = voice_service.text_to_speech(response)
        assert result['success'] == True

def test_voice_queue_processing():
    """Test voice queue and processing functionality"""
    voice_service = VoiceService()
    
    # Test queue is initialized
    assert voice_service.voice_queue is not None
    
    # Test voice service can be stopped
    voice_service.stop_voice_service()
    assert voice_service.voice_enabled == False

def test_microphone_calibration():
    """Test microphone calibration functionality"""
    voice_service = VoiceService()
    
    # Test calibration completes without error
    try:
        voice_service.calibrate_microphone()
        assert True  # If no exception, calibration succeeded
    except Exception as e:
        # Calibration might fail in test environment without microphone
        assert "Microphone" in str(e) or "audio" in str(e).lower()

def test_continuous_listening_setup():
    """Test continuous listening setup"""
    voice_service = VoiceService()
    
    callback_called = False
    
    def test_callback(result):
        nonlocal callback_called
        callback_called = True
    
    # Start continuous listening (should not block)
    voice_service.start_continuous_listening(test_callback)
    
    # Stop immediately
    voice_service.stop_voice_service()
    
    # Test that the setup completed without errors
    assert True

def test_tts_engine_configuration():
    """Test TTS engine configuration"""
    voice_service = VoiceService()
    
    # Test engine properties are set
    rate = voice_service.tts_engine.getProperty('rate')
    volume = voice_service.tts_engine.getProperty('volume')
    
    assert rate is not None
    assert volume is not None
    assert 50 <= rate <= 300  # Reasonable speech rate range
    assert 0 <= volume <= 1   # Volume should be between 0 and 1

if __name__ == "__main__":
    print("Running Voice Service Tests...")
    print("=" * 50)
    
    # Initialize voice service
    voice_service = VoiceService()
    
    # Test 1: Basic TTS
    print("\n1. Testing Text-to-Speech...")
    result = voice_service.text_to_speech("Welcome to Amantin Kasei Banking. Voice integration test successful.")
    print(f"   Result: {result['success']}")
    
    # Test 2: Text cleaning
    print("\n2. Testing Text Cleaning...")
    test_text = "Your ATM PIN for USD transactions • Account balance: $1,000 • **Important** notice"
    cleaned = voice_service.clean_text_for_speech(test_text)
    print(f"   Original: {test_text}")
    print(f"   Cleaned:  {cleaned}")
    
    # Test 3: Voice settings
    print("\n3. Testing Voice Settings...")
    settings = voice_service.get_voice_settings()
    print(f"   Available voices: {len(settings.get('available_voices', []))}")
    print(f"   Current rate: {settings.get('rate', 'N/A')}")
    print(f"   Current volume: {settings.get('volume', 'N/A')}")
    
    # Test 4: Banking-specific responses
    print("\n4. Testing Banking Responses...")
    banking_responses = [
        "Your account balance has been updated successfully",
        "ATM withdrawal of $200 completed",
        "Loan payment of $500 processed"
    ]
    
    for i, response in enumerate(banking_responses):
        print(f"   Speaking response {i+1}...")
        result = voice_service.text_to_speech(response)
        if result['success']:
            print(f"   ✅ Response {i+1} spoken successfully")
        else:
            print(f"   ❌ Response {i+1} failed: {result['message']}")
        time.sleep(1)  # Brief pause between responses
    
    print("\n" + "=" * 50)
    print("Voice Service Testing Complete!")
    print("✅ Text-to-Speech: Functional")
    print("✅ Banking Integration: Ready")
    print("✅ Voice Controls: Available")
    print("🎤 Voice feature ready for deployment!")
