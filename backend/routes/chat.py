from flask import Blueprint, request, jsonify
from services.rag_service import RAGService
import traceback

chat_bp = Blueprint('chat', __name__)
rag_service = RAGService()

@chat_bp.route('/chat', methods=['POST'])
def chat():
    """
    Handle chat requests with RAG support
    """
    try:
        data = request.json
        message = data.get('message', '')
        history = data.get('history', [])
        
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        # Get response from RAG service
        response = rag_service.get_response(message, history)
        
        return jsonify({
            'response': response,
            'sources': rag_service.get_sources()
        })
    
    except Exception as e:
        print(f"Error in chat endpoint: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': 'Internal server error'}), 500

@chat_bp.route('/chat/upload', methods=['POST'])
def upload_document():
    """
    Upload and process document for RAG
    """
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'Empty filename'}), 400
        
        # Process and add to vector store
        result = rag_service.add_document(file)
        
        return jsonify({
            'success': True,
            'document_id': result['id'],
            'chunks': result['chunks']
        })
    
    except Exception as e:
        print(f"Error uploading document: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': 'Failed to process document'}), 500
