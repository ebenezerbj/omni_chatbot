#!/usr/bin/env python3
"""
Voice Integration Service for Amantin Kasei Banking Chatbot
Handles speech-to-text and text-to-speech functionality
"""

import speech_recognition as sr
import pyttsx3
import threading
import queue
import json
from flask import request, jsonify
import logging

class VoiceService:
    def __init__(self):
        """Initialize voice recognition and text-to-speech engines"""
        # Speech Recognition
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Text-to-Speech
        self.tts_engine = pyttsx3.init()
        self.setup_tts_engine()
        
        # Voice processing queue
        self.voice_queue = queue.Queue()
        
        # Configuration
        self.voice_enabled = True
        self.language = 'en-US'
        
        # Setup logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        # Calibrate microphone for ambient noise
        self.calibrate_microphone()
    
    def setup_tts_engine(self):
        """Configure text-to-speech engine settings"""
        # Get available voices
        voices = self.tts_engine.getProperty('voices')
        
        # Set voice properties
        if voices:
            # Try to find a female voice for banking professional tone
            for voice in voices:
                if 'female' in voice.name.lower() or 'zira' in voice.name.lower():
                    self.tts_engine.setProperty('voice', voice.id)
                    break
            else:
                # Use first available voice if no female voice found
                self.tts_engine.setProperty('voice', voices[0].id)
        
        # Set speech rate and volume
        self.tts_engine.setProperty('rate', 180)  # Moderate speaking rate
        self.tts_engine.setProperty('volume', 0.8)  # 80% volume
    
    def calibrate_microphone(self):
        """Calibrate microphone for ambient noise reduction"""
        try:
            with self.microphone as source:
                self.logger.info("Calibrating microphone for ambient noise...")
                self.recognizer.adjust_for_ambient_noise(source, duration=2)
                self.logger.info("Microphone calibrated successfully")
        except Exception as e:
            self.logger.error(f"Microphone calibration failed: {str(e)}")
    
    def speech_to_text(self, audio_data=None, timeout=5):
        """
        Convert speech to text
        
        Args:
            audio_data: Pre-recorded audio data (optional)
            timeout: Maximum time to wait for speech
            
        Returns:
            dict: {'success': bool, 'text': str, 'confidence': float, 'error': str}
        """
        try:
            if audio_data is None:
                # Record from microphone
                with self.microphone as source:
                    self.logger.info("Listening for speech...")
                    # Listen for audio with timeout
                    audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=10)
            else:
                audio = audio_data
            
            # Recognize speech using Google Speech Recognition
            self.logger.info("Processing speech...")
            text = self.recognizer.recognize_google(audio, language=self.language)
            
            # Get confidence (if available)
            confidence = getattr(self.recognizer, 'confidence', 0.95)
            
            self.logger.info(f"Speech recognized: {text}")
            
            return {
                'success': True,
                'text': text,
                'confidence': confidence,
                'error': None
            }
            
        except sr.WaitTimeoutError:
            return {
                'success': False,
                'text': '',
                'confidence': 0,
                'error': 'No speech detected within timeout period'
            }
        except sr.UnknownValueError:
            return {
                'success': False,
                'text': '',
                'confidence': 0,
                'error': 'Could not understand audio'
            }
        except sr.RequestError as e:
            return {
                'success': False,
                'text': '',
                'confidence': 0,
                'error': f'Speech recognition service error: {str(e)}'
            }
        except Exception as e:
            return {
                'success': False,
                'text': '',
                'confidence': 0,
                'error': f'Unexpected error: {str(e)}'
            }
    
    def text_to_speech(self, text, save_to_file=None):
        """
        Convert text to speech
        
        Args:
            text: Text to convert to speech
            save_to_file: Optional file path to save audio
            
        Returns:
            dict: {'success': bool, 'message': str, 'file_path': str}
        """
        try:
            if not text or not text.strip():
                return {
                    'success': False,
                    'message': 'No text provided for speech synthesis',
                    'file_path': None
                }
            
            # Clean text for better pronunciation
            cleaned_text = self.clean_text_for_speech(text)
            
            if save_to_file:
                # Save to file
                self.tts_engine.save_to_file(cleaned_text, save_to_file)
                self.tts_engine.runAndWait()
                
                return {
                    'success': True,
                    'message': 'Text converted to speech and saved to file',
                    'file_path': save_to_file
                }
            else:
                # Speak directly
                self.tts_engine.say(cleaned_text)
                self.tts_engine.runAndWait()
                
                return {
                    'success': True,
                    'message': 'Text spoken successfully',
                    'file_path': None
                }
                
        except Exception as e:
            self.logger.error(f"Text-to-speech error: {str(e)}")
            return {
                'success': False,
                'message': f'Text-to-speech error: {str(e)}',
                'file_path': None
            }
    
    def clean_text_for_speech(self, text):
        """
        Clean and optimize text for better speech synthesis
        
        Args:
            text: Raw text to clean
            
        Returns:
            str: Cleaned text optimized for speech
        """
        # Remove markdown formatting
        import re
        
        # Remove markdown bold/italic
        text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
        text = re.sub(r'\*(.*?)\*', r'\1', text)
        
        # Remove markdown links
        text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
        
        # Replace bullet points with spoken equivalents
        text = re.sub(r'^\s*[•·▪▫◦‣⁃]\s*', 'Point: ', text, flags=re.MULTILINE)
        text = re.sub(r'^\s*[-*]\s*', 'Point: ', text, flags=re.MULTILINE)
        
        # Replace numbers at start of lines with ordinal speech
        text = re.sub(r'^\s*(\d+)\.\s*', r'Number \1: ', text, flags=re.MULTILINE)
        
        # Banking-specific replacements for better pronunciation
        banking_replacements = {
            'ATM': 'A T M',
            'PIN': 'P I N',
            'API': 'A P I',
            'SMS': 'S M S',
            'USD': 'U S Dollars',
            'EUR': 'Euros',
            'GBP': 'British Pounds',
            'CEO': 'C E O',
            'CFO': 'C F O',
            'KYC': 'K Y C',
            'AML': 'A M L',
            'SWIFT': 'Swift',
            'IBAN': 'I B A N'
        }
        
        for abbrev, replacement in banking_replacements.items():
            text = re.sub(r'\b' + abbrev + r'\b', replacement, text, flags=re.IGNORECASE)
        
        # Clean up extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def process_voice_command(self, audio_data=None):
        """
        Complete voice processing pipeline: speech-to-text + chatbot response + text-to-speech
        
        Args:
            audio_data: Optional pre-recorded audio data
            
        Returns:
            dict: Complete interaction result
        """
        # Step 1: Convert speech to text
        stt_result = self.speech_to_text(audio_data)
        
        if not stt_result['success']:
            error_message = "I'm sorry, I didn't understand that. Could you please try again?"
            self.text_to_speech(error_message)
            return {
                'success': False,
                'user_speech': '',
                'chatbot_response': error_message,
                'stt_result': stt_result,
                'tts_result': {'success': True, 'message': 'Error message spoken'}
            }
        
        user_text = stt_result['text']
        self.logger.info(f"User said: {user_text}")
        
        # Step 2: Get chatbot response (you'll need to integrate with your existing chatbot)
        try:
            # This would integrate with your existing ChatBot service
            # For now, we'll create a placeholder response
            from app.services.chatbot_service import ChatBotService
            
            chatbot = ChatBotService()
            chatbot_response = chatbot.get_response(user_text)
            
        except Exception as e:
            self.logger.error(f"Chatbot integration error: {str(e)}")
            chatbot_response = "I'm experiencing technical difficulties. Please try typing your question or contact customer service."
        
        # Step 3: Convert response to speech
        tts_result = self.text_to_speech(chatbot_response)
        
        return {
            'success': True,
            'user_speech': user_text,
            'chatbot_response': chatbot_response,
            'stt_result': stt_result,
            'tts_result': tts_result
        }
    
    def start_continuous_listening(self, callback=None):
        """
        Start continuous voice recognition in background thread
        
        Args:
            callback: Function to call when speech is detected
        """
        def listen_continuously():
            while self.voice_enabled:
                try:
                    result = self.process_voice_command()
                    if callback and result['success']:
                        callback(result)
                except Exception as e:
                    self.logger.error(f"Continuous listening error: {str(e)}")
        
        # Start listening thread
        listen_thread = threading.Thread(target=listen_continuously, daemon=True)
        listen_thread.start()
        
        self.logger.info("Continuous voice listening started")
    
    def stop_voice_service(self):
        """Stop voice service and cleanup resources"""
        self.voice_enabled = False
        self.logger.info("Voice service stopped")
    
    def get_voice_settings(self):
        """Get current voice service settings"""
        voices = self.tts_engine.getProperty('voices')
        current_voice = self.tts_engine.getProperty('voice')
        
        return {
            'voice_enabled': self.voice_enabled,
            'language': self.language,
            'rate': self.tts_engine.getProperty('rate'),
            'volume': self.tts_engine.getProperty('volume'),
            'current_voice': current_voice,
            'available_voices': [{'id': v.id, 'name': v.name} for v in voices] if voices else []
        }
    
    def update_voice_settings(self, settings):
        """Update voice service settings"""
        if 'rate' in settings:
            self.tts_engine.setProperty('rate', settings['rate'])
        
        if 'volume' in settings:
            self.tts_engine.setProperty('volume', settings['volume'])
        
        if 'voice' in settings:
            self.tts_engine.setProperty('voice', settings['voice'])
        
        if 'language' in settings:
            self.language = settings['language']
        
        if 'enabled' in settings:
            self.voice_enabled = settings['enabled']


# Flask routes for voice integration
def create_voice_routes(app, voice_service):
    """Create Flask routes for voice functionality"""
    
    @app.route('/api/voice/speech-to-text', methods=['POST'])
    def speech_to_text():
        """Endpoint for speech-to-text conversion"""
        try:
            # Handle audio file upload or real-time recording
            if 'audio' in request.files:
                audio_file = request.files['audio']
                # Process uploaded audio file
                # Implementation would depend on file format handling
                pass
            else:
                # Real-time microphone input
                result = voice_service.speech_to_text()
                return jsonify(result)
            
        except Exception as e:
            return jsonify({
                'success': False,
                'text': '',
                'confidence': 0,
                'error': str(e)
            }), 500
    
    @app.route('/api/voice/text-to-speech', methods=['POST'])
    def text_to_speech():
        """Endpoint for text-to-speech conversion"""
        try:
            data = request.get_json()
            text = data.get('text', '')
            save_file = data.get('save_to_file', None)
            
            result = voice_service.text_to_speech(text, save_file)
            return jsonify(result)
            
        except Exception as e:
            return jsonify({
                'success': False,
                'message': str(e),
                'file_path': None
            }), 500
    
    @app.route('/api/voice/process-command', methods=['POST'])
    def process_voice_command():
        """Endpoint for complete voice interaction"""
        try:
            result = voice_service.process_voice_command()
            return jsonify(result)
            
        except Exception as e:
            return jsonify({
                'success': False,
                'user_speech': '',
                'chatbot_response': 'Voice processing error occurred',
                'error': str(e)
            }), 500
    
    @app.route('/api/voice/settings', methods=['GET'])
    def get_voice_settings():
        """Get voice service settings"""
        try:
            settings = voice_service.get_voice_settings()
            return jsonify(settings)
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/voice/settings', methods=['POST'])
    def update_voice_settings():
        """Update voice service settings"""
        try:
            data = request.get_json()
            voice_service.update_voice_settings(data)
            return jsonify({'success': True, 'message': 'Settings updated'})
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)}), 500


if __name__ == "__main__":
    # Test voice service
    voice_service = VoiceService()
    
    print("Voice Service Test")
    print("=" * 50)
    
    # Test TTS
    print("Testing Text-to-Speech...")
    voice_service.text_to_speech("Welcome to Amantin Kasei Banking. How can I assist you today?")
    
    # Test STT
    print("Testing Speech-to-Text (speak now)...")
    result = voice_service.speech_to_text()
    print(f"Recognition result: {result}")
    
    # Test complete pipeline
    print("Testing complete voice pipeline...")
    complete_result = voice_service.process_voice_command()
    print(f"Complete result: {complete_result}")
