import openai
import os
from dotenv import load_dotenv

load_dotenv()

print('OpenAI version:', openai.__version__)

api_key = os.getenv('OPENAI_API_KEY')
print('API key found:', bool(api_key))

try:
    # Test basic initialization
    client = openai.OpenAI(api_key=api_key)
    print('✅ Client created successfully')
    
    # Test API call
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": "Say hi in 3 words"}],
        max_tokens=10
    )
    
    print('✅ Response:', response.choices[0].message.content)
    
except Exception as e:
    print('❌ Error:', str(e))
    import traceback
    traceback.print_exc()
