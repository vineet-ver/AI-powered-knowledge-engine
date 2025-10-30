from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os

# Import routes
from routes.chat import chat_bp
from routes.data_analysis import data_analysis_bp
from routes.trends import trends_bp
from routes.knowledge_base import knowledge_base_bp

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Configure CORS for production
allowed_origins = [
    "http://localhost:3000",
    os.getenv("FRONTEND_URL", "http://localhost:3000"),
]

# Add all Vercel preview URLs
if os.getenv("FLASK_ENV") == "production":
    allowed_origins.append("https://*.vercel.app")

CORS(app, resources={
    r"/api/*": {
        "origins": allowed_origins,
        "methods": ["GET", "POST", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"]
    }
})

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max file size
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'uploads')

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Register blueprints
app.register_blueprint(chat_bp, url_prefix='/api')
app.register_blueprint(data_analysis_bp, url_prefix='/api')
app.register_blueprint(trends_bp, url_prefix='/api')
app.register_blueprint(knowledge_base_bp, url_prefix='/api')

@app.route('/')
def index():
    return jsonify({
        'name': 'InsightSphere API',
        'version': '1.0.0',
        'status': 'online'
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV', 'development') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug, threaded=True)
