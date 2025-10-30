from flask import Blueprint, request, jsonify
from services.vector_store import VectorStore
import traceback

knowledge_base_bp = Blueprint('knowledge_base', __name__)
vector_store = VectorStore()

@knowledge_base_bp.route('/knowledge-base', methods=['GET'])
def get_documents():
    """
    Get all documents in the knowledge base
    """
    try:
        documents = vector_store.list_documents()
        return jsonify({'documents': documents})
    
    except Exception as e:
        print(f"Error fetching documents: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': 'Failed to fetch documents'}), 500

@knowledge_base_bp.route('/knowledge-base/<doc_id>', methods=['DELETE'])
def delete_document(doc_id):
    """
    Delete a document from the knowledge base
    """
    try:
        result = vector_store.delete_document(doc_id)
        
        if result:
            return jsonify({'success': True})
        else:
            return jsonify({'error': 'Document not found'}), 404
    
    except Exception as e:
        print(f"Error deleting document: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': 'Failed to delete document'}), 500

@knowledge_base_bp.route('/knowledge-base/search', methods=['POST'])
def search_knowledge_base():
    """
    Perform semantic search on knowledge base
    """
    try:
        data = request.json
        query = data.get('query', '')
        top_k = data.get('top_k', 5)
        
        if not query:
            return jsonify({'error': 'Query is required'}), 400
        
        # Search vector store
        results = vector_store.search(query, top_k)
        
        return jsonify({'results': results})
    
    except Exception as e:
        print(f"Error searching knowledge base: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': 'Failed to search knowledge base'}), 500
