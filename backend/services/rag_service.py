from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
from services.vector_store import VectorStore
import PyPDF2
import io
import uuid
from datetime import datetime

class RAGService:
    """
    Retrieval-Augmented Generation service for chat
    """
    
    def __init__(self):
        self.vector_store = VectorStore()
        self.current_sources = []
        
        # Initialize a smaller, free model for inference
        # Using distilGPT2 as a lightweight alternative
        try:
            self.model_name = "distilgpt2"
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModelForCausalLM.from_pretrained(self.model_name)
            self.generator = pipeline('text-generation', model=self.model, tokenizer=self.tokenizer)
        except Exception as e:
            print(f"Error loading model: {e}")
            self.generator = None
    
    def add_document(self, file):
        """
        Process and add a document to the vector store
        """
        filename = file.filename
        file_ext = filename.split('.')[-1].lower()
        
        # Read file content
        content = self._extract_text(file, file_ext)
        
        # Split into chunks
        chunks = self._chunk_text(content)
        
        # Generate metadata
        doc_id = str(uuid.uuid4())
        metadata = [{
            'id': doc_id,
            'title': filename,
            'type': file_ext.upper(),
            'added_at': str(datetime.now()),
            'size': f"{len(content)} chars",
            'chunk_index': i
        } for i in range(len(chunks))]
        
        # Add to vector store
        self.vector_store.add_documents(chunks, metadata)
        
        return {
            'id': doc_id,
            'chunks': len(chunks)
        }
    
    def _extract_text(self, file, file_ext):
        """
        Extract text from various file types
        """
        if file_ext == 'pdf':
            pdf_reader = PyPDF2.PdfReader(io.BytesIO(file.read()))
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text()
            return text
        
        elif file_ext == 'txt':
            return file.read().decode('utf-8')
        
        else:
            # For other formats, try to read as text
            try:
                return file.read().decode('utf-8')
            except:
                return ""
    
    def _chunk_text(self, text, chunk_size=500, overlap=50):
        """
        Split text into overlapping chunks
        """
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), chunk_size - overlap):
            chunk = ' '.join(words[i:i + chunk_size])
            if chunk:
                chunks.append(chunk)
        
        return chunks if chunks else [text]
    
    def get_response(self, message, history=None):
        """
        Generate response using RAG
        """
        # Search for relevant context
        context_docs = self.vector_store.search(message, top_k=3)
        self.current_sources = context_docs
        
        # Build context
        context = "\n\n".join([doc['text'][:200] for doc in context_docs]) if context_docs else ""
        
        # Build prompt
        if context:
            prompt = f"Context: {context}\n\nQuestion: {message}\n\nAnswer:"
        else:
            prompt = f"Question: {message}\n\nAnswer:"
        
        # Generate response
        if self.generator:
            try:
                response = self.generator(
                    prompt,
                    max_length=200,
                    num_return_sequences=1,
                    temperature=0.7,
                    do_sample=True,
                    pad_token_id=self.tokenizer.eos_token_id
                )[0]['generated_text']
                
                # Extract only the answer part
                answer = response.split("Answer:")[-1].strip()
                return answer if answer else "I understand your question. Based on the available context, I can help you with that."
            except Exception as e:
                print(f"Error generating response: {e}")
                return self._fallback_response(message, context_docs)
        else:
            return self._fallback_response(message, context_docs)
    
    def _fallback_response(self, message, context_docs):
        """
        Fallback response when model is not available
        """
        if context_docs:
            return f"Based on the documents, here's what I found: {context_docs[0]['text'][:300]}..."
        else:
            return "I'm an AI assistant. I can help you analyze documents, data, and answer questions. Please upload some documents to get started!"
    
    def get_sources(self):
        """
        Get sources used in the last response
        """
        return self.current_sources
