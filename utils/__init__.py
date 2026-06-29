"""
Utility package for Jarvis Assistant
Contains helper functions, logging, and common utilities
"""

# Import all utility functions for easy access
from .helpers import (
    extract_numbers,
    extract_email,
    generate_id,
    format_time,
    clean_text,
    is_valid_command,
    get_random_greeting,
    get_random_farewell,
    truncate_text,
    safe_divide,
    get_timestamp,
    validate_url,
    sanitize_filename,
    get_file_extension,
    is_audio_file,
    is_video_file,
    is_image_file,
    human_readable_size,
    get_system_info,
    check_internet_connection,
    wait_for_seconds,
    retry_on_failure,
    safe_json_load,
    safe_json_save,
    merge_dicts,
    flatten_list,
    chunk_list,
    capitalize_words,
    remove_emojis,
    count_words,
    get_domain_from_url,
    extract_hashtags,
    extract_mentions,
    parse_date_string,
    days_between_dates,
    is_valid_email,
    is_valid_phone,
    generate_strong_password,
    hash_password,
    verify_password,
    encode_base64,
    decode_base64
)

from .logger import (
    setup_logger,
    get_logger,
    log_command,
    log_error,
    log_info,
    log_warning,
    log_debug,
    LogManager,
    LoggerConfig
)

# Define what gets imported with "from utils import *"
__all__ = [
    # From helpers
    'extract_numbers',
    'extract_email',
    'generate_id',
    'format_time',
    'clean_text',
    'is_valid_command',
    'get_random_greeting',
    'get_random_farewell',
    'truncate_text',
    'safe_divide',
    'get_timestamp',
    'validate_url',
    'sanitize_filename',
    'get_file_extension',
    'is_audio_file',
    'is_video_file',
    'is_image_file',
    'human_readable_size',
    'get_system_info',
    'check_internet_connection',
    'wait_for_seconds',
    'retry_on_failure',
    'safe_json_load',
    'safe_json_save',
    'merge_dicts',
    'flatten_list',
    'chunk_list',
    'capitalize_words',
    'remove_emojis',
    'count_words',
    'get_domain_from_url',
    'extract_hashtags',
    'extract_mentions',
    'parse_date_string',
    'days_between_dates',
    'is_valid_email',
    'is_valid_phone',
    'generate_strong_password',
    'hash_password',
    'verify_password',
    'encode_base64',
    'decode_base64',
    
    # From logger
    'setup_logger',
    'get_logger',
    'log_command',
    'log_error',
    'log_info',
    'log_warning',
    'log_debug',
    'LogManager',
    'LoggerConfig'
]

# Package metadata
__version__ = "1.0.0"
__author__ = "Jarvis Assistant"
__description__ = "Utility functions for personal assistant"