"""
Settings management for Jarvis Assistant
Handles loading, saving, and managing user settings
"""

import json
import os
from typing import Any, Dict, Optional
from pathlib import Path
import shutil
from datetime import datetime

from .constants import DEFAULT_SETTINGS, APP_NAME

class Settings:
    """
    Settings manager for Jarvis Assistant
    Manages user preferences and configuration
    """
    
    def __init__(self, settings_file: str = "data/settings.json"):
        """
        Initialize settings manager
        
        Args:
            settings_file: Path to settings JSON file
        """
        self.settings_file = settings_file
        self.settings: Dict[str, Any] = {}
        self.backup_file = f"{settings_file}.backup"
        self.version = APP_NAME
        
        # Create data directory if it doesn't exist
        os.makedirs(os.path.dirname(settings_file), exist_ok=True)
        
        # Load settings
        self.load()
    
    def load(self) -> Dict[str, Any]:
        """
        Load settings from file
        
        Returns:
            Dictionary of settings
        """
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r', encoding='utf-8') as f:
                    loaded = json.load(f)
                    # Merge with defaults to ensure all keys exist
                    self.settings = {**DEFAULT_SETTINGS, **loaded}
            else:
                self.settings = DEFAULT_SETTINGS.copy()
                self.save()
            
            return self.settings
        
        except json.JSONDecodeError:
            print(f"⚠️ Corrupted settings file: {self.settings_file}")
            # Try to load backup
            if os.path.exists(self.backup_file):
                print("🔄 Attempting to restore from backup...")
                try:
                    with open(self.backup_file, 'r', encoding='utf-8') as f:
                        self.settings = json.load(f)
                    print("✅ Restored from backup")
                    return self.settings
                except:
                    pass
            
            # If all fails, use defaults
            print("🔄 Using default settings")
            self.settings = DEFAULT_SETTINGS.copy()
            self.save()
            return self.settings
        
        except Exception as e:
            print(f"⚠️ Error loading settings: {e}")
            self.settings = DEFAULT_SETTINGS.copy()
            return self.settings
    
    def save(self) -> bool:
        """
        Save current settings to file
        
        Returns:
            True if successful, False otherwise
        """
        try:
            # Create backup of existing file
            if os.path.exists(self.settings_file):
                shutil.copy2(self.settings_file, self.backup_file)
            
            # Save settings
            with open(self.settings_file, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, indent=2, ensure_ascii=False)
            
            return True
        
        except Exception as e:
            print(f"⚠️ Error saving settings: {e}")
            return False
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get a setting value
        
        Args:
            key: Setting key
            default: Default value if key doesn't exist
        
        Returns:
            Setting value or default
        """
        return self.settings.get(key, default)
    
    def set(self, key: str, value: Any) -> bool:
        """
        Set a setting value
        
        Args:
            key: Setting key
            value: Value to set
        
        Returns:
            True if successful, False otherwise
        """
        self.settings[key] = value
        return self.save()
    
    def update(self, updates: Dict[str, Any]) -> bool:
        """
        Update multiple settings
        
        Args:
            updates: Dictionary of settings to update
        
        Returns:
            True if successful, False otherwise
        """
        self.settings.update(updates)
        return self.save()
    
    def reset(self) -> bool:
        """
        Reset settings to defaults
        
        Returns:
            True if successful, False otherwise
        """
        self.settings = DEFAULT_SETTINGS.copy()
        return self.save()
    
    def reset_key(self, key: str) -> bool:
        """
        Reset a specific setting to default
        
        Args:
            key: Setting key
        
        Returns:
            True if successful, False otherwise
        """
        if key in DEFAULT_SETTINGS:
            self.settings[key] = DEFAULT_SETTINGS[key]
            return self.save()
        return False
    
    def export_settings(self, filepath: str) -> bool:
        """
        Export settings to a file
        
        Args:
            filepath: Path to export file
        
        Returns:
            True if successful, False otherwise
        """
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, indent=2, ensure_ascii=False)
            return True
        except:
            return False
    
    def import_settings(self, filepath: str) -> bool:
        """
        Import settings from a file
        
        Args:
            filepath: Path to import file
        
        Returns:
            True if successful, False otherwise
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                imported = json.load(f)
                self.settings.update(imported)
                return self.save()
        except:
            return False
    
    @property
    def as_dict(self) -> Dict[str, Any]:
        """Get all settings as dictionary"""
        return self.settings.copy()
    
    def __getitem__(self, key: str) -> Any:
        """Get setting using dictionary syntax"""
        return self.get(key)
    
    def __setitem__(self, key: str, value: Any):
        """Set setting using dictionary syntax"""
        self.set(key, value)
    
    def __contains__(self, key: str) -> bool:
        """Check if setting exists"""
        return key in self.settings
    
    def __iter__(self):
        """Iterate over settings"""
        return iter(self.settings)
    
    def __len__(self) -> int:
        """Get number of settings"""
        return len(self.settings)
    
    def __repr__(self) -> str:
        """String representation"""
        return f"Settings(keys={list(self.settings.keys())})"
    
    def __str__(self) -> str:
        """String representation"""
        return json.dumps(self.settings, indent=2, ensure_ascii=False)


# Global settings instance
_settings_instance: Optional[Settings] = None

def get_settings() -> Settings:
    """
    Get the global settings instance
    
    Returns:
        Settings instance
    """
    global _settings_instance
    if _settings_instance is None:
        _settings_instance = Settings()
    return _settings_instance


# Example usage and testing
if __name__ == "__main__":
    # Test settings
    settings = get_settings()
    
    print("=" * 50)
    print("Settings Test")
    print("=" * 50)
    
    # Get all settings
    print("All settings:")
    for key, value in settings.as_dict.items():
        print(f"  {key}: {value}")
    
    # Get specific setting
    rate = settings.get('voice_rate')
    print(f"\nVoice rate: {rate}")
    
    # Set a setting
    settings.set('voice_rate', 200)
    print(f"Updated voice rate: {settings.get('voice_rate')}")
    
    # Reset to default
    settings.reset_key('voice_rate')
    print(f"Reset voice rate: {settings.get('voice_rate')}")
    
    print("\n✅ Settings test complete!")