"""
Setup script for InsightSphere backend
Downloads required NLTK data and prepares the environment
"""
import sys
import os

def download_nltk_data():
    """Download required NLTK datasets"""
    try:
        import nltk
        print("Downloading NLTK data...")
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)
        nltk.download('averaged_perceptron_tagger', quiet=True)
        nltk.download('wordnet', quiet=True)
        print("✓ NLTK data downloaded successfully")
        return True
    except Exception as e:
        print(f"✗ Error downloading NLTK data: {e}")
        return False

def create_directories():
    """Create required directories"""
    try:
        dirs = ['uploads', 'data']
        for dir_name in dirs:
            path = os.path.join(os.path.dirname(__file__), dir_name)
            os.makedirs(path, exist_ok=True)
        print("✓ Directories created successfully")
        return True
    except Exception as e:
        print(f"✗ Error creating directories: {e}")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'flask',
        'transformers',
        'sentence_transformers',
        'faiss',
        'pandas',
        'plotly',
        'nltk',
        'textblob'
    ]
    
    missing = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing.append(package)
    
    if missing:
        print(f"✗ Missing packages: {', '.join(missing)}")
        print("  Run: pip install -r requirements.txt")
        return False
    else:
        print("✓ All required packages are installed")
        return True

def download_models():
    """Download required AI models"""
    try:
        from sentence_transformers import SentenceTransformer
        print("Downloading embedding model (this may take a while)...")
        model = SentenceTransformer('all-MiniLM-L6-v2')
        print("✓ Embedding model downloaded successfully")
        return True
    except Exception as e:
        print(f"✗ Error downloading models: {e}")
        return False

def main():
    """Main setup function"""
    print("=" * 50)
    print("InsightSphere Backend Setup")
    print("=" * 50)
    print()
    
    steps = [
        ("Checking dependencies", check_dependencies),
        ("Creating directories", create_directories),
        ("Downloading NLTK data", download_nltk_data),
        ("Downloading AI models", download_models)
    ]
    
    for step_name, step_func in steps:
        print(f"\n{step_name}...")
        if not step_func():
            print(f"\n✗ Setup failed at: {step_name}")
            sys.exit(1)
    
    print("\n" + "=" * 50)
    print("✓ Setup completed successfully!")
    print("=" * 50)
    print("\nYou can now run the server with: python app.py")

if __name__ == "__main__":
    main()
