import requests
import feedparser
from datetime import datetime
from textblob import TextBlob
from typing import List, Dict
import os

class TrendAnalyzer:
    """
    Real-time trend analysis from multiple sources
    """
    
    def __init__(self):
        self.github_token = os.getenv('GITHUB_TOKEN', '')
        self.reddit_client_id = os.getenv('REDDIT_CLIENT_ID', '')
        self.reddit_client_secret = os.getenv('REDDIT_CLIENT_SECRET', '')
    
    def get_trends(self, source: str, limit: int = 10) -> List[Dict]:
        """
        Get trends from specified source
        """
        if source == 'news':
            return self._get_news_trends(limit)
        elif source == 'github':
            return self._get_github_trends(limit)
        elif source == 'reddit':
            return self._get_reddit_trends(limit)
        else:
            return []
    
    def _get_news_trends(self, limit: int) -> List[Dict]:
        """
        Get trending news using RSS feeds
        """
        trends = []
        
        # Multiple free news RSS feeds
        feeds = [
            'http://rss.cnn.com/rss/cnn_topstories.rss',
            'http://feeds.bbci.co.uk/news/rss.xml',
            'https://news.google.com/rss'
        ]
        
        try:
            for feed_url in feeds[:1]:  # Use first feed for now
                feed = feedparser.parse(feed_url)
                for entry in feed.entries[:limit]:
                    # Analyze sentiment
                    sentiment_result = self.analyze_text(entry.get('title', '') + ' ' + entry.get('summary', ''))
                    
                    trends.append({
                        'title': entry.get('title', 'No title'),
                        'source': f"News - {feed.feed.get('title', 'Unknown')}",
                        'sentiment': sentiment_result['sentiment'],
                        'score': sentiment_result['score'],
                        'url': entry.get('link', ''),
                        'published': entry.get('published', 'Unknown')
                    })
        except Exception as e:
            print(f"Error fetching news trends: {e}")
        
        return trends[:limit]
    
    def _get_github_trends(self, limit: int) -> List[Dict]:
        """
        Get trending GitHub repositories
        """
        trends = []
        
        try:
            # GitHub trending API (unofficial)
            url = 'https://api.github.com/search/repositories'
            params = {
                'q': 'stars:>1000 created:>2024-01-01',
                'sort': 'stars',
                'order': 'desc',
                'per_page': limit
            }
            
            headers = {}
            if self.github_token:
                headers['Authorization'] = f'token {self.github_token}'
            
            response = requests.get(url, params=params, headers=headers, timeout=10)
            
            if response.status_code == 200:
                repos = response.json().get('items', [])
                for repo in repos:
                    # Analyze repository description
                    description = repo.get('description', '') or ''
                    sentiment_result = self.analyze_text(description)
                    
                    trends.append({
                        'title': repo.get('full_name', 'Unknown'),
                        'source': f"GitHub - {repo.get('language', 'Unknown')}",
                        'sentiment': sentiment_result['sentiment'],
                        'score': repo.get('stargazers_count', 0) / 1000,  # Normalize score
                        'description': description,
                        'url': repo.get('html_url', '')
                    })
        except Exception as e:
            print(f"Error fetching GitHub trends: {e}")
        
        return trends[:limit]
    
    def _get_reddit_trends(self, limit: int) -> List[Dict]:
        """
        Get trending Reddit posts
        """
        trends = []
        
        try:
            # Use Reddit JSON API (no auth required for public data)
            subreddits = ['worldnews', 'technology', 'science']
            
            for subreddit in subreddits[:1]:  # Use first subreddit for now
                url = f'https://www.reddit.com/r/{subreddit}/hot.json'
                headers = {'User-Agent': 'InsightSphere/1.0'}
                
                response = requests.get(url, headers=headers, timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    posts = data.get('data', {}).get('children', [])
                    
                    for post in posts[:limit]:
                        post_data = post.get('data', {})
                        title = post_data.get('title', '')
                        
                        # Analyze sentiment
                        sentiment_result = self.analyze_text(title)
                        
                        trends.append({
                            'title': title,
                            'source': f"Reddit - r/{subreddit}",
                            'sentiment': sentiment_result['sentiment'],
                            'score': min(post_data.get('score', 0) / 100, 10),  # Normalize score
                            'url': f"https://reddit.com{post_data.get('permalink', '')}"
                        })
        except Exception as e:
            print(f"Error fetching Reddit trends: {e}")
        
        return trends[:limit]
    
    def analyze_text(self, text: str) -> Dict:
        """
        Perform sentiment analysis and extract keywords
        """
        if not text:
            return {
                'sentiment': 'neutral',
                'score': 0,
                'polarity': 0,
                'subjectivity': 0
            }
        
        # Sentiment analysis using TextBlob
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        # Determine sentiment category
        if polarity > 0.1:
            sentiment = 'positive'
        elif polarity < -0.1:
            sentiment = 'negative'
        else:
            sentiment = 'neutral'
        
        # Normalize score
        score = abs(polarity) * 10
        
        return {
            'sentiment': sentiment,
            'score': round(score, 2),
            'polarity': round(polarity, 3),
            'subjectivity': round(subjectivity, 3),
            'keywords': [word for word in blob.words if len(word) > 4][:5]
        }
