import json
import datetime
import os

class NotesManager:
    def __init__(self):
        self.data_file = "data/notes.json"
        self.notes = self.load_notes()
    
    def load_notes(self):
        """Load notes from file"""
        try:
            with open(self.data_file, 'r') as f:
                return json.load(f)
        except:
            return []
    
    def save_notes(self):
        """Save notes to file"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w') as f:
            json.dump(self.notes, f, indent=2)
    
    def add_note(self, content):
        """Add a new note"""
        note = {
            'content': content,
            'created': datetime.datetime.now().isoformat(),
            'id': len(self.notes) + 1
        }
        self.notes.append(note)
        self.save_notes()
        return f"Note added: {content}"
    
    def get_notes(self):
        """Get all notes"""
        if not self.notes:
            return "No notes found"
        
        result = "Your notes: "
        for note in self.notes:
            date = datetime.datetime.fromisoformat(note['created']).strftime("%b %d")
            result += f"{note['id']}. {note['content']} (Created: {date}). "
        return result
    
    def delete_note(self, note_id):
        """Delete a note by ID"""
        for i, note in enumerate(self.notes):
            if note['id'] == note_id:
                self.notes.pop(i)
                self.save_notes()
                return f"Note {note_id} deleted"
        return f"Note {note_id} not found"

# Global instance
notes_manager = NotesManager()

def add_note(command):
    """Add a note"""
    # Remove "note" from command
    note_content = command.replace('note', '').strip()
    return notes_manager.add_note(note_content)

def read_notes():
    """Read all notes"""
    return notes_manager.get_notes()