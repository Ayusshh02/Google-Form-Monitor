import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key from environment
api_key = os.getenv('PUSHBULLET_API_KEY')

if not api_key:
    print("❌ PUSHBULLET_API_KEY not found in .env file")
    exit(1)

print(f"API Key: {api_key[:5]}...{api_key[-5:]}")

# Test direct API call instead of using the library
try:
    headers = {
        'Access-Token': api_key,
        'Content-Type': 'application/json'
    }
    
    # Get user info to test API key
    response = requests.get('https://api.pushbullet.com/v2/users/me', headers=headers)
    
    if response.status_code == 200:
        print("✅ API key is valid! Connected to Pushbullet API successfully.")
        print(f"User: {response.json().get('name', 'Unknown')}")
    else:
        print(f"❌ API request failed with status code: {response.status_code}")
        print(f"Error: {response.text}")
        
except Exception as e:
    print(f"❌ Error: {e}")