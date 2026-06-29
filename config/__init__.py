"""
Configuration package for Jarvis Assistant
Handles settings, constants, and configuration management
"""

from .settings import Settings, get_settings
from .constants import (
    APP_NAME,
    APP_VERSION,
    APP_AUTHOR,
    APP_DESCRIPTION,
    SUPPORTED_LANGUAGES,
    VOICE_GENDERS,
    WAKE_WORDS,
    DEFAULT_SETTINGS,
    CommandCategories,
    LogLevels,
    SystemCommands,
    WebCommands,
    MediaCommands,
    UtilityCommands
)
from .config_manager import ConfigManager, get_config_manager

__all__ = [
    'Settings',
    'get_settings',
    'ConfigManager',
    'get_config_manager',
    'APP_NAME',
    'APP_VERSION',
    'APP_AUTHOR',
    'APP_DESCRIPTION',
    'SUPPORTED_LANGUAGES',
    'VOICE_GENDERS',
    'WAKE_WORDS',
    'DEFAULT_SETTINGS',
    'CommandCategories',
    'LogLevels',
    'SystemCommands',
    'WebCommands',
    'MediaCommands',
    'UtilityCommands'
]

__version__ = "1.0.0"