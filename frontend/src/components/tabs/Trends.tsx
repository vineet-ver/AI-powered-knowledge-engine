'use client';

import { useState, useEffect } from 'react';
import { TrendingUp, Newspaper, Github, MessageCircle } from 'lucide-react';

interface TrendItem {
  title: string;
  source: string;
  sentiment: 'positive' | 'negative' | 'neutral';
  score: number;
}

export default function Trends() {
  const [trends, setTrends] = useState<TrendItem[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [selectedSource, setSelectedSource] = useState<'news' | 'github' | 'reddit'>('news');

  const fetchTrends = async (source: string) => {
    setIsLoading(true);
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/api/trends/${source}`);
      const data = await response.json();
      setTrends(data.trends || []);
    } catch (error) {
      console.error('Error fetching trends:', error);
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    fetchTrends(selectedSource);
  }, [selectedSource]);

  const getSentimentColor = (sentiment: string) => {
    switch (sentiment) {
      case 'positive': return 'text-green-400';
      case 'negative': return 'text-red-400';
      default: return 'text-gray-400';
    }
  };

  return (
    <div className="space-y-6">
      <div className="glass p-6 rounded-2xl">
        <h2 className="text-2xl font-bold text-white mb-2">Real-Time Trend Analyzer</h2>
        <p className="text-gray-400 mb-6">
          Discover trending topics with AI-powered sentiment analysis
        </p>

        <div className="flex gap-4">
          <button
            onClick={() => setSelectedSource('news')}
            className={`flex items-center gap-2 px-4 py-2 rounded-lg transition-all ${
              selectedSource === 'news'
                ? 'bg-gradient-to-r from-blue-500/20 to-purple-500/20 border border-blue-400/30'
                : 'glass-dark hover:bg-white/5'
            }`}
          >
            <Newspaper className="w-5 h-5" />
            <span>News</span>
          </button>
          <button
            onClick={() => setSelectedSource('github')}
            className={`flex items-center gap-2 px-4 py-2 rounded-lg transition-all ${
              selectedSource === 'github'
                ? 'bg-gradient-to-r from-blue-500/20 to-purple-500/20 border border-blue-400/30'
                : 'glass-dark hover:bg-white/5'
            }`}
          >
            <Github className="w-5 h-5" />
            <span>GitHub</span>
          </button>
          <button
            onClick={() => setSelectedSource('reddit')}
            className={`flex items-center gap-2 px-4 py-2 rounded-lg transition-all ${
              selectedSource === 'reddit'
                ? 'bg-gradient-to-r from-blue-500/20 to-purple-500/20 border border-blue-400/30'
                : 'glass-dark hover:bg-white/5'
            }`}
          >
            <MessageCircle className="w-5 h-5" />
            <span>Reddit</span>
          </button>
        </div>
      </div>

      <div className="glass p-6 rounded-2xl">
        <h3 className="text-xl font-bold text-white mb-4">Trending Topics</h3>
        
        {isLoading ? (
          <div className="flex items-center justify-center py-12">
            <div className="animate-spin rounded-full h-12 w-12 border-4 border-blue-500 border-t-transparent"></div>
          </div>
        ) : (
          <div className="space-y-4">
            {trends.length === 0 ? (
              <p className="text-gray-400 text-center py-8">No trends available. Click refresh to load.</p>
            ) : (
              trends.map((trend, index) => (
                <div key={index} className="glass-dark p-4 rounded-xl">
                  <div className="flex items-start justify-between">
                    <div className="flex-1">
                      <h4 className="text-white font-medium mb-1">{trend.title}</h4>
                      <p className="text-sm text-gray-400">{trend.source}</p>
                    </div>
                    <div className="flex flex-col items-end">
                      <span className={`text-sm font-medium ${getSentimentColor(trend.sentiment)}`}>
                        {trend.sentiment}
                      </span>
                      <span className="text-xs text-gray-500">Score: {trend.score}</span>
                    </div>
                  </div>
                </div>
              ))
            )}
          </div>
        )}
      </div>
    </div>
  );
}
