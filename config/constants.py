"""
Constants and enums for Jarvis Assistant
Contains all fixed values, enums, and configuration constants
"""

from enum import Enum, auto
from typing import Dict, List, Any

# ==================== APP INFORMATION ====================

APP_NAME = "Jarvis Assistant"
APP_VERSION = "2.0.0"
APP_AUTHOR = "Jarvis Team"
APP_DESCRIPTION = "A personal AI assistant like Jarvis"
APP_WEBSITE = "https://github.com/jarvis-assistant"
APP_REPO = "https://github.com/jarvis-assistant/jarvis"

# ==================== SUPPORTED FEATURES ====================

SUPPORTED_LANGUAGES = {
    'en-US': 'English (US)',
    'en-GB': 'English (UK)',
    'hi-IN': 'Hindi',
    'es-ES': 'Spanish',
    'fr-FR': 'French',
    'de-DE': 'German',
    'ja-JP': 'Japanese',
    'zh-CN': 'Chinese (Simplified)',
}

VOICE_GENDERS = {
    'male': 'Male Voice',
    'female': 'Female Voice',
    'neutral': 'Neutral Voice'
}

WAKE_WORDS = {
    'hey jarvis': 'Hey Jarvis',
    'hello jarvis': 'Hello Jarvis',
    'jarvis': 'Jarvis',
    'ok jarvis': 'OK Jarvis',
}

# ==================== DEFAULT SETTINGS ====================

DEFAULT_SETTINGS: Dict[str, Any] = {
    # Voice Settings
    'voice_rate': 150,
    'voice_volume': 0.9,
    'voice_gender': 'male',
    'voice_language': 'en-US',
    
    # Wake Word
    'wake_word': 'hey jarvis',
    'wake_word_sensitivity': 0.8,
    
    # Locations
    'default_city': 'London',
    'default_country': 'US',
    'timezone': 'UTC',
    
    # News
    'news_country': 'us',
    'news_category': 'general',
    'news_max_articles': 5,
    
    # System
    'auto_start': False,
    'minimize_to_tray': False,
    'run_on_startup': False,
    'debug_mode': False,
    'log_level': 'info',
    
    # AI
    'ai_model': 'gpt-3.5-turbo',
    'ai_temperature': 0.7,
    'ai_max_tokens': 150,
    
    # Weather
    'weather_unit': 'metric',  # metric or imperial
    'weather_forecast_days': 3,
    
    # Email
    'email_provider': 'gmail',
    'email_check_interval': 300,  # seconds
    
    # Music
    'music_folder': '~/Music',
    'music_player': 'default',
    'music_volume': 70,
    
    # UI
    'theme': 'dark',
    'font_size': 12,
    'show_notifications': True,
    'sound_effects': True,
}

# ==================== ENUMS ====================

class CommandCategories(Enum):
    """Command categories"""
    SYSTEM = "System Commands"
    WEB = "Web Commands"
    MEDIA = "Media Commands"
    UTILITY = "Utility Commands"
    AI = "AI Commands"
    PRODUCTIVITY = "Productivity Commands"
    COMMUNICATION = "Communication Commands"
    INFORMATION = "Information Commands"
    ENTERTAINMENT = "Entertainment Commands"
    SMART_HOME = "Smart Home Commands"
    
class LogLevels(Enum):
    """Log levels"""
    DEBUG = "debug"
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"

class VoiceGender(Enum):
    """Voice gender options"""
    MALE = "male"
    FEMALE = "female"
    NEUTRAL = "neutral"

class TemperatureUnit(Enum):
    """Temperature units"""
    CELSIUS = "metric"
    FAHRENHEIT = "imperial"
    KELVIN = "kelvin"

# ==================== COMMAND LISTS ====================

class SystemCommands:
    """System-related commands"""
    SHUTDOWN = ['shutdown', 'turn off', 'power off']
    RESTART = ['restart', 'reboot']
    LOCK = ['lock', 'lock screen']
    SLEEP = ['sleep', 'suspend']
    VOLUME = ['volume', 'set volume']
    BRIGHTNESS = ['brightness', 'set brightness']
    OPEN_APP = ['open', 'launch', 'start']

class WebCommands:
    """Web-related commands"""
    OPEN = ['open', 'go to', 'browse']
    SEARCH = ['search', 'google', 'find']
    YOUTUBE = ['youtube', 'video']
    GITHUB = ['github', 'repo']
    GMAIL = ['gmail', 'email']
    SOCIAL = ['twitter', 'facebook', 'instagram', 'linkedin']

class MediaCommands:
    """Media-related commands"""
    PLAY = ['play', 'start music']
    PAUSE = ['pause', 'stop']
    NEXT = ['next', 'skip']
    PREVIOUS = ['previous', 'back']
    VOLUME_UP = ['volume up', 'louder']
    VOLUME_DOWN = ['volume down', 'quieter']
    MUTE = ['mute', 'silent']

class UtilityCommands:
    """Utility commands"""
    TIME = ['time', 'current time', 'what time']
    DATE = ['date', 'today', 'what date']
    WEATHER = ['weather', 'temperature', 'forecast']
    NEWS = ['news', 'headlines', 'latest news']
    REMINDER = ['reminder', 'remind me', 'alert']
    NOTE = ['note', 'write note', 'remember']
    CALCULATE = ['calculate', 'compute', 'math']
    TRANSLATE = ['translate', 'convert']

# ==================== FILE PATHS ====================

CONFIG_FILE = "config/default_config.json"
DATA_DIR = "data"
LOGS_DIR = "logs"
MODELS_DIR = "models"
CACHE_DIR = "cache"

# ==================== API ENDPOINTS ====================

API_ENDPOINTS = {
    'weather': 'http://api.openweathermap.org/data/2.5',
    'news': 'https://newsapi.org/v2',
    'dictionary': 'https://api.dictionaryapi.dev/api/v2/entries/en',
    'jokes': 'https://v2.jokeapi.dev/joke',
    'translate': 'https://translate.googleapis.com/translate_a/single',
}

# ==================== MAX LIMITS ====================

MAX_REMINDERS = 100
MAX_NOTES = 500
MAX_HISTORY = 1000
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB
MAX_UPLOAD_SIZE = 50 * 1024 * 1024  # 50 MB

# ==================== TIMEOUTS ====================

COMMAND_TIMEOUT = 30  # seconds
AI_RESPONSE_TIMEOUT = 60
WEATHER_FETCH_TIMEOUT = 10
NEWS_FETCH_TIMEOUT = 10
EMAIL_FETCH_TIMEOUT = 15

# ==================== ERROR MESSAGES ====================

ERROR_MESSAGES = {
    'speech_recognition': "Sorry, I couldn't understand that.",
    'command_not_found': "I don't understand that command.",
    'api_error': "Service is currently unavailable.",
    'network_error': "Network connection issue.",
    'permission_error': "Permission denied.",
    'file_error': "File operation failed.",
    'ai_error': "AI service error.",
    'timeout': "Operation timed out.",
    'invalid_input': "Invalid input provided.",
}

# ==================== SUCCESS MESSAGES ====================

SUCCESS_MESSAGES = {
    'command_executed': "Command executed successfully.",
    'reminder_set': "Reminder set!",
    'note_saved': "Note saved!",
    'email_sent': "Email sent successfully!",
    'settings_updated': "Settings updated!",
}

# ==================== REGULAR EXPRESSIONS ====================

REGEX_PATTERNS = {
    'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
    'phone': r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
    'url': r'https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+',
    'number': r'\d+',
    'decimal': r'\d+\.\d+',
    'time': r'\d{1,2}:\d{2}(?::\d{2})?(?:\s?[AP]M?)?',
    'date': r'\d{1,2}[/-]\d{1,2}[/-]\d{2,4}',
    'hashtag': r'#\w+',
    'mention': r'@\w+',
}

# ==================== THEME COLORS ====================

THEME_COLORS = {
    'dark': {
        'background': '#1a1a1a',
        'foreground': '#ffffff',
        'primary': '#007bff',
        'secondary': '#6c757d',
        'success': '#28a745',
        'danger': '#dc3545',
        'warning': '#ffc107',
        'info': '#17a2b8',
    },
    'light': {
        'background': '#ffffff',
        'foreground': '#000000',
        'primary': '#007bff',
        'secondary': '#6c757d',
        'success': '#28a745',
        'danger': '#dc3545',
        'warning': '#ffc107',
        'info': '#17a2b8',
    }
}

# ==================== EMOJI MAPPINGS ====================

COMMAND_EMOJIS = {
    'time': '🕐',
    'date': '📅',
    'weather': '🌤️',
    'news': '📰',
    'email': '📧',
    'music': '🎵',
    'video': '🎬',
    'reminder': '⏰',
    'note': '📝',
    'settings': '⚙️',
    'system': '💻',
    'search': '🔍',
    'ai': '🤖',
    'joke': '😂',
    'calc': '🧮',
    'translate': '🌐',
    'help': '❓',
    'info': 'ℹ️',
    'error': '❌',
    'success': '✅',
    'warning': '⚠️',
}