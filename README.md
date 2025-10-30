# InsightSphere: AI-Powered Real-Time Knowledge Engine

<div align="center">

![InsightSphere](https://img.shields.io/badge/InsightSphere-AI%20Knowledge%20Engine-blue?style=for-the-badge)
![Next.js](https://img.shields.io/badge/Next.js-14-black?style=for-the-badge&logo=next.js)
![Python](https://img.shields.io/badge/Python-3.9+-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-black?style=for-the-badge&logo=flask)

**A real-time, AI-driven knowledge discovery and insight platform combining intelligent search, data analysis, and conversational AI**

[Features](#-features) • [Tech Stack](#-tech-stack) • [Installation](#-installation) • [Usage](#-usage) • [API](#-api-endpoints)

</div>

---

## 🌟 Features

### 🧩 Smart RAG (Retrieval-Augmented Generation) System
- Upload PDFs, text files, and documents
- Automatic text extraction and chunking
- Vector embeddings with FAISS
- Natural language Q&A about your documents
- Free open-source LLMs (Hugging Face)

### 📊 Auto Data Analyzer
- Upload CSV and JSON files
- Automatic statistical analysis
- Correlation matrices and insights
- Interactive visualizations (Plotly charts)
- Natural language queries: "Which column has the highest values?"

### 📰 Real-Time Trend Analyzer
- Track trending topics from News, GitHub, and Reddit
- AI-powered sentiment analysis
- Topic modeling and keyword extraction
- Dynamic dashboards with live data

### 🎯 Insight Chatbot
- Conversational AI assistant
- Context-aware responses
- Document-based knowledge retrieval
- Summarization and insights

### 🎨 Modern UI
- Glassmorphism design
- Responsive layout
- Dark theme
- Real-time updates

---

## 🛠️ Tech Stack

### Frontend
- **Framework**: Next.js 14 with TypeScript
- **Styling**: Tailwind CSS
- **UI Components**: Lucide Icons, Framer Motion
- **Data Fetching**: TanStack Query (React Query)
- **Visualizations**: Plotly.js, React Plotly
- **State Management**: Zustand

### Backend
- **Framework**: Flask 3.0
- **AI/ML**: 
  - Hugging Face Transformers
  - Sentence Transformers
  - PyTorch
- **Vector Store**: FAISS
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly, Matplotlib, Seaborn
- **NLP**: NLTK, TextBlob, spaCy
- **Web Scraping**: BeautifulSoup4, Newspaper3k
- **PDF Processing**: PyPDF2, pdfplumber

### Database
- **Vector DB**: FAISS (local)
- **Data Storage**: SQLite (optional)

---

## 📦 Installation

### Prerequisites
- **Node.js** 18+ and npm/yarn
- **Python** 3.9+
- **Git**

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd Knowledge_Engine
```

### 2. Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Create environment file
cp .env.local.example .env.local

# Edit .env.local and set:
# NEXT_PUBLIC_API_URL=http://localhost:5000
```

### 3. Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows PowerShell:
venv\Scripts\Activate.ps1
# Windows CMD:
venv\Scripts\activate.bat
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env

# Download required NLTK data (one-time setup)
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

---

## 🚀 Usage

### Start the Backend Server
```bash
cd backend
venv\Scripts\Activate.ps1  # Activate virtual environment
python app.py
```
Backend will run on `http://localhost:5000`

### Start the Frontend Development Server
```bash
cd frontend
npm run dev
```
Frontend will run on `http://localhost:3000`

### Access the Application
Open your browser and navigate to: `http://localhost:3000`

---

## 📱 Application Tabs

### 1. Data Insight
- Upload CSV or JSON files
- View automatic statistical analysis
- Explore interactive charts
- Get AI-generated insights

### 2. AI Chat
- Ask questions about uploaded documents
- Get context-aware responses
- Summarize lengthy documents
- Natural conversation interface

### 3. Trends
- View trending topics from News, GitHub, Reddit
- Sentiment analysis for each trend
- Switch between sources
- Real-time updates

### 4. Knowledge Base
- Browse all uploaded documents
- Semantic search across documents
- Manage document library
- Delete documents

---

## 🔌 API Endpoints

### Chat Endpoints
```
POST /api/chat
- Send message to AI chatbot
Body: { "message": "string", "history": [] }

POST /api/chat/upload
- Upload document for RAG
Body: FormData with file
```

### Data Analysis Endpoints
```
POST /api/analyze-data
- Analyze CSV/JSON file
Body: FormData with file

POST /api/query-data
- Query data with natural language
Body: { "query": "string", "data_id": "string" }
```

### Trends Endpoints
```
GET /api/trends/{source}
- Get trends from source (news/github/reddit)

POST /api/trends/analyze
- Analyze text for sentiment and topics
Body: { "text": "string" }
```

### Knowledge Base Endpoints
```
GET /api/knowledge-base
- List all documents

DELETE /api/knowledge-base/{doc_id}
- Delete a document

POST /api/knowledge-base/search
- Semantic search
Body: { "query": "string", "top_k": 5 }
```

---

## 🎯 Usage Examples

### Upload and Analyze Data
1. Go to **Data Insight** tab
2. Upload a CSV file
3. View automatic analysis:
   - Statistical summary
   - Distribution plots
   - Correlation matrix
   - AI insights

### Chat with Documents
1. Go to **AI Chat** tab
2. Upload PDF/text documents (or use upload API)
3. Ask questions:
   - "Summarize this document in 5 points"
   - "What are the key findings?"
   - "Explain the methodology"

### Track Trends
1. Go to **Trends** tab
2. Select source (News/GitHub/Reddit)
3. View trending topics with sentiment scores
4. Click to explore more

---

## 🧪 Development

### Project Structure
```
Knowledge_Engine/
├── frontend/
│   ├── src/
│   │   ├── app/              # Next.js app directory
│   │   ├── components/       # React components
│   │   │   ├── layout/       # Header, Sidebar
│   │   │   ├── tabs/         # Main tab components
│   │   │   └── ui/           # Reusable UI components
│   │   └── lib/              # Utilities
│   ├── public/               # Static assets
│   └── package.json
│
├── backend/
│   ├── routes/               # API routes
│   │   ├── chat.py
│   │   ├── data_analysis.py
│   │   ├── trends.py
│   │   └── knowledge_base.py
│   ├── services/             # Business logic
│   │   ├── rag_service.py
│   │   ├── data_analyzer.py
│   │   ├── trend_analyzer.py
│   │   └── vector_store.py
│   ├── data/                 # FAISS index storage
│   ├── uploads/              # Temporary file uploads
│   ├── app.py                # Flask app
│   └── requirements.txt
│
└── README.md
```

### Adding New Features
1. **Frontend**: Add component in `frontend/src/components/`
2. **Backend**: Add route in `backend/routes/` and service in `backend/services/`
3. **API Integration**: Update API calls in frontend components

---

## 🚢 Deployment

### Frontend (Vercel)
```bash
cd frontend
vercel
```

### Backend (Render/Hugging Face Spaces)
1. **Render**:
   - Create new Web Service
   - Connect repository
   - Build command: `pip install -r requirements.txt`
   - Start command: `python app.py`

2. **Hugging Face Spaces**:
   - Create new Space (Gradio/Flask)
   - Upload backend files
   - Set environment variables

---

## 🔧 Configuration

### Environment Variables

#### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:5000
```

#### Backend (.env)
```env
FLASK_ENV=development
PORT=5000
GITHUB_TOKEN=your_token_here
REDDIT_CLIENT_ID=your_id_here
REDDIT_CLIENT_SECRET=your_secret_here
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is open source and available under the MIT License.

---

## 🙏 Acknowledgments

- **Hugging Face** for free AI models
- **FAISS** for efficient vector search
- **Next.js** and **Flask** communities
- Open source contributors

---

## 📧 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Contact the development team

---

<div align="center">

**Built with ❤️ using free and open-source tools**

[⬆ Back to Top](#insightsphere-ai-powered-real-time-knowledge-engine)

</div>
