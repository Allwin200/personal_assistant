import speech_recognition as sr
import threading
import time

class WakeWordDetector:
    def __init__(self, wake_word="hey jarvis"):
        self.wake_word = wake_word.lower()
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.is_listening = True
    
    def detect(self):
        """Detect wake word"""
        try:
            with self.microphone as source:
                print("Waiting for wake word...")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=3, phrase_time_limit=3)
                
                text = self.recognizer.recognize_google(audio).lower()
                if self.wake_word in text:
                    print(f"Wake word detected: {text}")
                    return True
                
        except:
            pass
        
        return False
    
    def continuous_detect(self, callback):
        """Continuously listen for wake word"""
        def detection_loop():
            while self.is_listening:
                if self.detect():
                    callback()
                time.sleep(0.1)
        
        thread = threading.Thread(target=detection_loop, daemon=True)
        thread.start()
    
    def stop(self):
        """Stop detection"""
        self.is_listening = False