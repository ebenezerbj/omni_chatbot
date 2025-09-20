"""
Simple HTTP-based OpenAI client to avoid library compatibility issues
"""

import json
import requests
import logging
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)

class SimpleOpenAIClient:
    """
    Simple HTTP-based OpenAI client that avoids library compatibility issues
    """
    
    def __init__(self, api_key: str):
        """Initialize with API key"""
        self.api_key = api_key
        self.base_url = "https://api.openai.com/v1"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    def chat_completions_create(self, model: str, messages: List[Dict], 
                               max_tokens: int = 500, temperature: float = 0.7,
                               response_format: Optional[Dict] = None) -> Dict:
        """
        Create chat completion using direct HTTP request
        
        Args:
            model: Model to use (e.g. 'gpt-3.5-turbo')
            messages: List of message dictionaries
            max_tokens: Maximum tokens to generate
            temperature: Randomness (0.0 to 1.0)
            response_format: Optional response format specification
            
        Returns:
            Dict with completion response
        """
        url = f"{self.base_url}/chat/completions"
        
        data = {
            "model": model,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": temperature
        }
        
        if response_format:
            data["response_format"] = response_format
        
        try:
            response = requests.post(url, headers=self.headers, json=data, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            
            # Format response to match OpenAI library structure
            class Choice:
                def __init__(self, message_content):
                    self.message = type('Message', (), {'content': message_content})
            
            class MockResponse:
                def __init__(self, content):
                    self.choices = [Choice(content)]
            
            return MockResponse(result['choices'][0]['message']['content'])
            
        except requests.exceptions.RequestException as e:
            logger.error(f"HTTP request error: {e}")
            raise Exception(f"OpenAI API request failed: {e}")
        except (KeyError, IndexError) as e:
            logger.error(f"Response parsing error: {e}")
            raise Exception(f"Failed to parse OpenAI response: {e}")
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            raise Exception(f"OpenAI API call failed: {e}")
