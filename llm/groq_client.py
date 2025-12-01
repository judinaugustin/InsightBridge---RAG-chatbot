# llm/groq_client.py
import os
import requests
from dotenv import load_dotenv

load_dotenv()

# The API_KEY is now read directly from the environment variables
API_KEY = os.getenv("GROQ_API_KEY")
# Ensure the BASE_URL is set to the correct Groq endpoint
BASE_URL = os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai")
OFFLINE_MODE = os.getenv("OFFLINE_MODE", "false").lower() in ("1", "true", "yes")

def llm_chat(prompt, model="llama-3.1-8b-instant", max_tokens=1024, temperature=0.0):
    """
    Sends a prompt to Groq's Chat Completions API.
    """
    if OFFLINE_MODE:
        return f"[OFFLINE] Mock response for: {prompt[:50]}..."

    if not API_KEY:
        return "Error: GROQ_API_KEY is missing. Please check your .env file."
        
    # The full URL for chat completions endpoint
    url = f"{BASE_URL}/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    # Payload structure must strictly adhere to the Groq/OpenAI standard
    payload = {
        "model": model,
        "messages": [
            # System message sets the persona
            {"role": "system", "content": "You are InsightBridge, an expert industrial AI assistant. You answer technical questions precisely."},
            # User message contains the prompt
            {"role": "user", "content": prompt}
        ],
        # Using the recommended 'max_completion_tokens'
        "max_completion_tokens": max_tokens, 
        "temperature": temperature
    }

    try:
        r = requests.post(url, json=payload, headers=headers, timeout=30)
        
        # Check for non-200 status codes and raise an exception
        # This will catch 400, 401, 403, 404, etc.
        r.raise_for_status() 
        
        # Return the content of the assistant's message
        return r.json()["choices"][0]["message"]["content"]
        
    except requests.exceptions.HTTPError as e:
        # If we get a 400 Bad Request, include the server's error message
        try:
            error_data = r.json()
            return f"LLM API Error {r.status_code}: {error_data.get('error', {}).get('message', str(e))}"
        except:
            return f"LLM API Error {r.status_code}: Could not decode server response. Check API key."
            
    except requests.exceptions.RequestException as e:
        # Catch connection and timeout errors
        return f"LLM Connection Error: {e}"