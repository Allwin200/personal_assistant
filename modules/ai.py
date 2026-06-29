import openai
import os
from dotenv import load_dotenv

load_dotenv()

def ask_question(question):
    """Ask ChatGPT a question"""
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key:
        return "OpenAI API key not configured. Please add it to your .env file."
    
    try:
        openai.api_key = api_key
        
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are Jarvis, a helpful personal assistant. Respond concisely."},
                {"role": "user", "content": question}
            ],
            max_tokens=150,
            temperature=0.7
        )
        
        answer = response.choices[0].message.content
        return answer
    
    except Exception as e:
        return f"AI service error: {str(e)}"

def get_joke():
    """Get a joke"""
    import pyjokes
    return pyjokes.get_joke()

def get_definition(word):
    """Get word definition"""
    import requests
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if isinstance(data, list) and data:
            definition = data[0]['meanings'][0]['definitions'][0]['definition']
            return f"{word}: {definition}"
        else:
            return f"Could not find definition for {word}"
    
    except:
        return "Dictionary service unavailable"