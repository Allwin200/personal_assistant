import webbrowser
import pywhatkit as kit

def open_website(site_name):
    """Open a website"""
    sites = {
        'youtube': 'https://youtube.com',
        'google': 'https://google.com',
        'github': 'https://github.com',
        'gmail': 'https://gmail.com',
        'twitter': 'https://twitter.com',
        'linkedin': 'https://linkedin.com',
        'facebook': 'https://facebook.com',
        'instagram': 'https://instagram.com',
    }
    
    if site_name in sites:
        webbrowser.open(sites[site_name])
        return f"Opening {site_name}"
    else:
        # Try to open as URL
        webbrowser.open(f"https://{site_name}.com")
        return f"Opening {site_name}"

def search_google(query):
    """Search Google"""
    webbrowser.open(f"https://google.com/search?q={query}")
    return f"Searching for {query}"

def search_youtube(query):
    """Search YouTube"""
    kit.playonyt(query)
    return f"Searching YouTube for {query}"

def get_wikipedia_summary(topic):
    """Get Wikipedia summary"""
    import wikipedia
    try:
        summary = wikipedia.summary(topic, sentences=2)
        return summary
    except:
        return f"Could not find information about {topic}"