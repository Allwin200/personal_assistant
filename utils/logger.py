import logging
import datetime
import os

def setup_logger():
    """Setup logging configuration"""
    # Create logs directory
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    
    # Create log file with date
    date_str = datetime.datetime.now().strftime("%Y-%m-%d")
    log_file = os.path.join(log_dir, f"jarvis_{date_str}.log")
    
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()  # Also print to console
        ]
    )
    
    return logging.getLogger(__name__)

def log_command(command, response):
    """Log a command and its response"""
    logger = setup_logger()
    logger.info(f"Command: {command} -> Response: {response}")

def log_error(error):
    """Log an error"""
    logger = setup_logger()
    logger.error(f"Error: {error}")