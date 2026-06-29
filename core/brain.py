import webbrowser
import datetime
import os
import subprocess
from modules import (
    system, web, weather, email, 
    calendar, notes, music, news, ai
)

class CommandProcessor:
    def __init__(self, speech_manager):
        self.speech = speech_manager
        self.commands = {
            # Time & Date
            'time': self.get_time,
            'date': self.get_date,
            
            # System
            'shutdown': system.shutdown,
            'restart': system.restart,
            'lock': system.lock_screen,
            'volume': system.set_volume,
            
            # Web
            'open': web.open_website,
            'search': web.search_google,
            
            # Weather
            'weather': weather.get_weather,
            
            # Email
            'send email': email.send_email,
            'read email': email.read_emails,
            
            # Calendar
            'reminder': calendar.set_reminder,
            'show reminders': calendar.show_reminders,
            
            # Notes
            'note': notes.add_note,
            'read notes': notes.read_notes,
            
            # Music
            'play music': music.play_music,
            'pause': music.pause_music,
            'next': music.next_song,
            
            # News
            'news': news.get_headlines,
            
            # AI
            'ask': ai.ask_question,
        }
    
    def process(self, command):
        """Process and execute command"""
        if not command:
            return "I didn't hear anything. Please try again."
        
        # Check each command pattern
        for cmd_key, cmd_func in self.commands.items():
            if cmd_key in command:
                # Extract parameters if needed
                if cmd_key == 'search':
                    query = command.replace('search', '').strip()
                    return cmd_func(query)
                elif cmd_key == 'ask':
                    question = command.replace('ask', '').strip()
                    return cmd_func(question)
                elif cmd_key == 'send email':
                    return cmd_func(command)
                else:
                    return cmd_func()
        
        # Default response
        return "I don't understand that command. Please try again."
    
    def get_time(self):
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"The time is {current_time}"
    
    def get_date(self):
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        return f"Today is {current_date}"