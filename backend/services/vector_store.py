import os
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import pickle
from datetime import datetime
from typing import List, Dict
import uuid

class VectorStore:
    """
    FAISS-based vector store for document embeddings
    """
    
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)
        self.dimension = 384  # Embedding dimension for all-MiniLM-L6-v2
        self.index = faiss.IndexFlatL2(self.dimension)
        self.documents = []
        self.metadata = []
        
        # Use environment variable for storage path (important for deployment)
        base_path = os.getenv('DATA_PATH', os.path.join(os.path.dirname(__file__), '..', 'data'))
        self.storage_path = base_path
        os.makedirs(self.storage_path, exist_ok=True)
        
        # Load existing index if available
        self.load()
    
    def add_documents(self, texts: List[str], metadata: List[Dict] = None):
        """
        Add documents to the vector store
        """
        if not texts:
            return
        
        # Generate embeddings
        embeddings = self.model.encode(texts)
        embeddings = np.array(embeddings).astype('float32')
        
        # Add to FAISS index
        self.index.add(embeddings)
        
        # Store documents and metadata
        self.documents.extend(texts)
        
        if metadata:
            self.metadata.extend(metadata)
        else:
            self.metadata.extend([{'id': str(uuid.uuid4()), 'added_at': str(datetime.now())} for _ in texts])
        
        # Save index
        self.save()
    
    def search(self, query: str, top_k: int = 5):
        """
        Search for similar documents
        """
        if self.index.ntotal == 0:
            return []
        
        # Encode query
        query_embedding = self.model.encode([query])
        query_embedding = np.array(query_embedding).astype('float32')
        
        # Search
        distances, indices = self.index.search(query_embedding, min(top_k, self.index.ntotal))
        
        # Format results
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.documents):
                results.append({
                    'text': self.documents[idx],
                    'metadata': self.metadata[idx],
                    'score': float(distance)
                })
        
        return results
    
    def list_documents(self):
        """
        List all documents in the store
        """
        doc_dict = {}
        for doc, meta in zip(self.documents, self.metadata):
            doc_id = meta.get('id', str(uuid.uuid4()))
            if doc_id not in doc_dict:
                doc_dict[doc_id] = {
                    'id': doc_id,
                    'title': meta.get('title', 'Untitled'),
                    'type': meta.get('type', 'Unknown'),
                    'uploadedAt': meta.get('added_at', 'Unknown'),
                    'size': meta.get('size', 'Unknown')
                }
        
        return list(doc_dict.values())
    
    def delete_document(self, doc_id: str):
        """
        Delete a document by ID (simplified - rebuilds index)
        """
        # Filter out documents with matching ID
        new_docs = []
        new_meta = []
        
        for doc, meta in zip(self.documents, self.metadata):
            if meta.get('id') != doc_id:
                new_docs.append(doc)
                new_meta.append(meta)
        
        if len(new_docs) == len(self.documents):
            return False  # Document not found
        
        # Rebuild index
        self.documents = new_docs
        self.metadata = new_meta
        self.index = faiss.IndexFlatL2(self.dimension)
        
        if self.documents:
            embeddings = self.model.encode(self.documents)
            embeddings = np.array(embeddings).astype('float32')
            self.index.add(embeddings)
        
        self.save()
        return True
    
    def save(self):
        """
        Save index and documents to disk
        """
        try:
            faiss.write_index(self.index, os.path.join(self.storage_path, 'faiss.index'))
            with open(os.path.join(self.storage_path, 'documents.pkl'), 'wb') as f:
                pickle.dump({'documents': self.documents, 'metadata': self.metadata}, f)
        except Exception as e:
            print(f"Error saving index: {e}")
    
    def load(self):
        """
        Load index and documents from disk
        """
        try:
            index_path = os.path.join(self.storage_path, 'faiss.index')
            docs_path = os.path.join(self.storage_path, 'documents.pkl')
            
            if os.path.exists(index_path) and os.path.exists(docs_path):
                self.index = faiss.read_index(index_path)
                with open(docs_path, 'rb') as f:
                    data = pickle.load(f)
                    self.documents = data.get('documents', [])
                    self.metadata = data.get('metadata', [])
        except Exception as e:
            print(f"Error loading index: {e}")
    
    def clear(self):
        """
        Clear all documents from the store
        """
        self.index = faiss.IndexFlatL2(self.dimension)
        self.documents = []
        self.metadata = []
        self.save()
