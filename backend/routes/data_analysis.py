from flask import Blueprint, request, jsonify
from services.data_analyzer import DataAnalyzer
import traceback
import os

data_analysis_bp = Blueprint('data_analysis', __name__)
analyzer = DataAnalyzer()

@data_analysis_bp.route('/analyze-data', methods=['POST'])
def analyze_data():
    """
    Analyze uploaded CSV or JSON file
    """
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'Empty filename'}), 400
        
        # Get file extension
        filename = file.filename
        file_ext = os.path.splitext(filename)[1].lower()
        
        if file_ext not in ['.csv', '.json']:
            return jsonify({'error': 'Unsupported file type. Only CSV and JSON are supported'}), 400
        
        # Analyze the data
        result = analyzer.analyze_file(file, file_ext)
        
        return jsonify(result)
    
    except Exception as e:
        print(f"Error analyzing data: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': 'Failed to analyze data'}), 500

@data_analysis_bp.route('/query-data', methods=['POST'])
def query_data():
    """
    Answer natural language queries about uploaded data
    """
    try:
        data = request.json
        query = data.get('query', '')
        data_id = data.get('data_id', '')
        
        if not query:
            return jsonify({'error': 'Query is required'}), 400
        
        # Process query
        result = analyzer.query_data(query, data_id)
        
        return jsonify(result)
    
    except Exception as e:
        print(f"Error querying data: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': 'Failed to process query'}), 500
