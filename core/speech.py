import pyttsx3
import speech_recognition as sr
import threading
import queue

class SpeechManager:
    def __init__(self):
        # Text-to-Speech setup
        self.engine = pyttsx3.init()
        self.setup_voice()
        
        # Speech Recognition setup
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.audio_queue = queue.Queue()
        
    def setup_voice(self):
        """Configure voice settings"""
        self.engine.setProperty('rate', 150)    # Speed
        self.engine.setProperty('volume', 0.9)  # Volume
        
        # Get available voices
        voices = self.engine.getProperty('voices')
        # Select voice (0 = male, 1 = female on some systems)
        self.engine.setProperty('voice', voices[0].id)
    
    def speak(self, text):
        """Convert text to speech"""
        print(f"Jarvis: {text}")
        # Speak in a separate thread to avoid blocking
        def speak_thread():
            self.engine.say(text)
            self.engine.runAndWait()
        
        thread = threading.Thread(target=speak_thread)
        thread.start()
    
    def listen(self, timeout=5):
        """Listen for voice command"""
        try:
            with self.microphone as source:
                print("Listening...")
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                # Listen for audio
                audio = self.recognizer.listen(source, timeout=timeout)
                
                # Convert to text
                command = self.recognizer.recognize_google(audio).lower()
                print(f"You: {command}")
                return command
                
        except sr.UnknownValueError:
            return None
        except sr.RequestError:
            self.speak("Network error. Please check your internet connection.")
            return None
        except sr.WaitTimeoutError:
            return None
        except Exception as e:
            print(f"Error: {e}")
            return None
    
    def listen_in_background(self, callback):
        """Listen in background thread"""
        def listener_thread():
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source)
                while True:
                    try:
                        audio = self.recognizer.listen(source)
                        text = self.recognizer.recognize_google(audio).lower()
                        callback(text)
                    except:
                        pass
        
        thread = threading.Thread(target=listener_thread, daemon=True)
        thread.start()