import os
import subprocess
import ctypes

def shutdown():
    """Shutdown computer"""
    os.system("shutdown /s /t 5")
    return "Shutting down in 5 seconds"

def restart():
    """Restart computer"""
    os.system("shutdown /r /t 5")
    return "Restarting in 5 seconds"

def lock_screen():
    """Lock the screen"""
    ctypes.windll.user32.LockWorkStation()
    return "Screen locked"

def set_volume(level):
    """Set system volume (Windows)"""
    # 0-100
    from ctypes import cast, POINTER
    from comtypes import CLSCTX_ALL
    from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
    
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    volume.SetMasterVolumeLevelScalar(level/100, None)
    
    return f"Volume set to {level}%"

def open_application(app_name):
    """Open system application"""
    apps = {
        'notepad': 'notepad.exe',
        'calculator': 'calc.exe',
        'paint': 'mspaint.exe',
        'cmd': 'cmd.exe',
        'explorer': 'explorer.exe',
        'task manager': 'taskmgr.exe',
    }
    
    if app_name in apps:
        os.system(apps[app_name])
        return f"Opening {app_name}"
    else:
        return f"Application {app_name} not found"