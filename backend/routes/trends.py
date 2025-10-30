from flask import Blueprint, request, jsonify
from services.trend_analyzer import TrendAnalyzer
import traceback

trends_bp = Blueprint('trends', __name__)
trend_analyzer = TrendAnalyzer()

@trends_bp.route('/trends/<source>', methods=['GET'])
def get_trends(source):
    """
    Get trending topics from specified source (news, github, reddit)
    """
    try:
        if source not in ['news', 'github', 'reddit']:
            return jsonify({'error': 'Invalid source'}), 400
        
        # Fetch trends
        trends = trend_analyzer.get_trends(source)
        
        return jsonify({'trends': trends})
    
    except Exception as e:
        print(f"Error fetching trends: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': 'Failed to fetch trends'}), 500

@trends_bp.route('/trends/analyze', methods=['POST'])
def analyze_trend():
    """
    Analyze a specific trend with sentiment and topic modeling
    """
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        # Analyze trend
        result = trend_analyzer.analyze_text(text)
        
        return jsonify(result)
    
    except Exception as e:
        print(f"Error analyzing trend: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': 'Failed to analyze trend'}), 500
