import requests
import os
from dotenv import load_dotenv

load_dotenv()

def get_headlines():
    """Get top news headlines"""
    API_KEY = os.getenv('NEWS_API_KEY')
    
    if not API_KEY:
        return "News API key not configured"
    
    url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={API_KEY}"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if data.get('status') == 'ok':
            articles = data['articles'][:5]  # Top 5 headlines
            
            if not articles:
                return "No news found"
            
            result = "Top news headlines: "
            for i, article in enumerate(articles, 1):
                title = article['title']
                source = article['source']['name']
                result += f"{i}. {title} - {source}. "
            
            return result
        else:
            return "Failed to fetch news"
    
    except Exception as e:
        return f"News service unavailable: {str(e)}"

def get_category_news(category):
    """Get news by category"""
    API_KEY = os.getenv('NEWS_API_KEY')
    categories = ['business', 'entertainment', 'health', 'science', 'sports', 'technology']
    
    if category not in categories:
        return f"Category not found. Available: {', '.join(categories)}"
    
    url = f"https://newsapi.org/v2/top-headlines?country=us&category={category}&apiKey={API_KEY}"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if data.get('status') == 'ok':
            articles = data['articles'][:3]
            result = f"Top {category} news: "
            for article in articles:
                result += f"{article['title']}. "
            return result
        else:
            return f"Failed to fetch {category} news"
    
    except:
        return "News service unavailable"