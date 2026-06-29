import os
import random
import subprocess
import threading
import time

class MusicManager:
    def __init__(self):
        self.music_folder = os.path.expanduser("~/Music")
        self.current_song = None
        self.is_playing = False
        self.playlist = []
    
    def scan_music(self):
        """Scan music folder for songs"""
        music_files = []
        for root, dirs, files in os.walk(self.music_folder):
            for file in files:
                if file.endswith(('.mp3', '.wav', '.m4a', '.flac')):
                    music_files.append(os.path.join(root, file))
        return music_files
    
    def play_music(self):
        """Play music"""
        if not self.playlist:
            self.playlist = self.scan_music()
            if not self.playlist:
                return "No music files found"
            random.shuffle(self.playlist)
        
        if self.current_song is None:
            self.current_song = 0
        
        song = self.playlist[self.current_song]
        
        # Play using system default player
        if os.name == 'nt':  # Windows
            os.startfile(song)
        else:  # Linux/Mac
            subprocess.Popen(['xdg-open', song])
        
        self.is_playing = True
        song_name = os.path.basename(song)
        return f"Now playing: {song_name}"
    
    def next_song(self):
        """Play next song"""
        if self.playlist:
            self.current_song = (self.current_song + 1) % len(self.playlist)
            return self.play_music()
        return "No songs in playlist"
    
    def pause_music(self):
        """Pause music (Windows)"""
        if os.name == 'nt':
            # Use keyboard shortcut (Windows Media Player)
            import ctypes
            ctypes.windll.user32.keybd_event(0xB3, 0, 0, 0)  # Media Play/Pause
        return "Music paused"

# Global instance
music_manager = MusicManager()

def play_music():
    """Play music"""
    return music_manager.play_music()

def next_song():
    """Next song"""
    return music_manager.next_song()

def pause_music():
    """Pause music"""
    return music_manager.pause_music()