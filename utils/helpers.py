import re
import datetime
import random
import string

def extract_numbers(text):
    """Extract numbers from text"""
    numbers = re.findall(r'\d+', text)
    return [int(num) for num in numbers]

def extract_email(text):
    """Extract email from text"""
    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    emails = re.findall(pattern, text)
    return emails[0] if emails else None

def generate_id():
    """Generate random ID"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

def format_time(seconds):
    """Format seconds to HH:MM:SS"""
    return str(datetime.timedelta(seconds=seconds))

def clean_text(text):
    """Clean and normalize text"""
    # Remove extra spaces
    text = ' '.join(text.split())
    # Remove special characters (optional)
    text = re.sub(r'[^\w\s]', '', text)
    return text.lower()

def is_valid_command(text):
    """Check if text is a valid command"""
    # List of command keywords
    keywords = ['time', 'date', 'open', 'search', 'weather', 'email', 
                'reminder', 'note', 'play', 'news', 'ask']
    return any(keyword in text.lower() for keyword in keywords)