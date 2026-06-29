import json
import datetime
import threading
import time
import os

class CalendarManager:
    def __init__(self):
        self.data_file = "data/reminders.json"
        self.reminders = self.load_reminders()
        self.start_reminder_checker()
    
    def load_reminders(self):
        """Load reminders from file"""
        try:
            with open(self.data_file, 'r') as f:
                return json.load(f)
        except:
            return []
    
    def save_reminders(self):
        """Save reminders to file"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w') as f:
            json.dump(self.reminders, f, indent=2)
    
    def add_reminder(self, message, minutes_from_now):
        """Add a new reminder"""
        reminder_time = datetime.datetime.now() + datetime.timedelta(minutes=minutes_from_now)
        reminder = {
            'message': message,
            'time': reminder_time.isoformat(),
            'created': datetime.datetime.now().isoformat(),
            'completed': False
        }
        self.reminders.append(reminder)
        self.save_reminders()
        return f"Reminder set for {minutes_from_now} minutes: {message}"
    
    def check_reminders(self):
        """Check and trigger due reminders"""
        current_time = datetime.datetime.now()
        due_reminders = []
        
        for reminder in self.reminders:
            if not reminder['completed']:
                reminder_time = datetime.datetime.fromisoformat(reminder['time'])
                if current_time >= reminder_time:
                    due_reminders.append(reminder)
                    reminder['completed'] = True
        
        if due_reminders:
            self.save_reminders()
        
        return due_reminders
    
    def start_reminder_checker(self):
        """Start background thread to check reminders"""
        def check_loop():
            while True:
                due = self.check_reminders()
                if due:
                    # This will be handled by the main thread
                    self.pending_reminders = due
                time.sleep(30)  # Check every 30 seconds
        
        self.pending_reminders = []
        thread = threading.Thread(target=check_loop, daemon=True)
        thread.start()
    
    def get_pending_reminders(self):
        """Get any pending reminders"""
        pending = self.pending_reminders
        self.pending_reminders = []
        return pending

# Global instance
calendar_manager = CalendarManager()

def set_reminder(command):
    """Parse and set reminder"""
    # Example: "reminder to call mom in 10 minutes"
    import re
    match = re.search(r'in (\d+) minutes?', command)
    if match:
        minutes = int(match.group(1))
        message = command.replace('reminder', '').replace(f'in {minutes} minutes', '').strip()
        return calendar_manager.add_reminder(message, minutes)
    else:
        return "Please specify time. Example: reminder to call mom in 10 minutes"

def show_reminders():
    """Show all reminders"""
    reminders = calendar_manager.reminders
    if not reminders:
        return "No reminders set"
    
    pending = [r for r in reminders if not r['completed']]
    if not pending:
        return "All reminders completed!"
    
    result = "Your reminders: "
    for i, r in enumerate(pending, 1):
        time_str = datetime.datetime.fromisoformat(r['time']).strftime("%I:%M %p")
        result += f"{i}. {r['message']} at {time_str}. "
    return result