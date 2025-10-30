# 🚀 Quick Start Guide - InsightSphere

## First-Time Setup (Do this once)

### Prerequisites Check
- ✅ Node.js 18+ installed? Run: `node --version`
- ✅ Python 3.9+ installed? Run: `python --version`
- ✅ Git installed? Run: `git --version`

---

## 📦 Installation Steps

### Step 1: Frontend Setup
```powershell
# Navigate to frontend directory
cd frontend

# Install dependencies (already done if you just created the project)
npm install

# Create environment file
Copy-Item .env.local.example .env.local

# Edit .env.local and verify it contains:
# NEXT_PUBLIC_API_URL=http://localhost:5000
```

### Step 2: Backend Setup
```powershell
# Navigate to backend directory (from root)
cd backend

# Create Python virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1
# If you get an error about execution policy, run:
# Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Install Python dependencies (this may take 5-10 minutes)
pip install -r requirements.txt

# Run setup script to download models and NLTK data
python setup.py

# Create environment file
Copy-Item .env.example .env
```

---

## 🎯 Running the Application

### Terminal 1: Start Backend
```powershell
# From root directory
cd backend

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Start Flask server
python app.py
```
✅ Backend should be running at: http://localhost:5000

### Terminal 2: Start Frontend
```powershell
# From root directory (open a new terminal)
cd frontend

# Start Next.js development server
npm run dev
```
✅ Frontend should be running at: http://localhost:3000

### Access the Application
Open your browser and go to: **http://localhost:3000**

---

## 🧪 Testing the Features

### 1. Test Data Insight Tab
1. Click on "Data Insight" in the sidebar
2. Create a test CSV file (or use the sample below)
3. Upload and view automatic analysis

**Sample CSV Content:**
```csv
name,age,salary,department
John,30,50000,Engineering
Jane,25,45000,Marketing
Bob,35,60000,Engineering
Alice,28,52000,Sales
Charlie,32,55000,Engineering
```

### 2. Test AI Chat Tab
1. Click on "AI Chat"
2. Create a test text file with some content
3. Upload via the backend endpoint (or implement upload in chat)
4. Ask questions about the content

### 3. Test Trends Tab
1. Click on "Trends"
2. Select "News" source
3. View trending topics with sentiment analysis

### 4. Test Knowledge Base Tab
1. Click on "Knowledge Base"
2. View all uploaded documents
3. Try semantic search

---

## 🔧 Troubleshooting

### Frontend Issues

**Problem**: `npm install` fails
```powershell
# Clear npm cache
npm cache clean --force
# Try again
npm install
```

**Problem**: Port 3000 is already in use
```powershell
# Use different port
npm run dev -- -p 3001
```

### Backend Issues

**Problem**: Virtual environment activation fails
```powershell
# Set execution policy
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
# Try activation again
.\venv\Scripts\Activate.ps1
```

**Problem**: Package installation fails
```powershell
# Update pip
python -m pip install --upgrade pip
# Install packages one by one if needed
pip install flask flask-cors
```

**Problem**: Port 5000 is already in use
```powershell
# Edit backend/.env and change:
# PORT=5001
# Then update frontend/.env.local:
# NEXT_PUBLIC_API_URL=http://localhost:5001
```

**Problem**: FAISS installation fails on Windows
```powershell
# Install CPU version specifically
pip install faiss-cpu
```

**Problem**: Model download is slow
- This is normal for first-time setup
- Models are ~100-500MB
- They're cached for future use

---

## 📝 Development Tips

### VS Code Setup
1. Open the project folder in VS Code
2. Install recommended extensions (should prompt automatically)
3. Use the debugger configurations in `.vscode/launch.json`

### Running Both Servers
You can use VS Code's compound launch configuration:
1. Press F5
2. Select "Full Stack"
3. Both servers will start

### Hot Reload
- Frontend: Automatically reloads on file changes
- Backend: Restart server after code changes

---

## 🎨 Customization

### Change API URL
Frontend: Edit `frontend/.env.local`
```
NEXT_PUBLIC_API_URL=http://your-backend-url
```

### Add API Keys (Optional)
Backend: Edit `backend/.env`
```
GITHUB_TOKEN=your_token
REDDIT_CLIENT_ID=your_id
REDDIT_CLIENT_SECRET=your_secret
```

---

## 📚 Next Steps

1. ✅ Successfully run both frontend and backend
2. ✅ Test all four tabs
3. ✅ Upload sample data
4. ✅ Try the AI chat
5. 📖 Read the full README.md
6. 🎨 Customize the UI
7. 🚀 Deploy to production

---

## 🆘 Getting Help

- Check `README.md` for detailed documentation
- Review error messages in terminal
- Check browser console (F12) for frontend errors
- Check backend terminal for API errors

---

## 🎉 Success Checklist

- [ ] Frontend running on http://localhost:3000
- [ ] Backend running on http://localhost:5000
- [ ] Can see the InsightSphere UI
- [ ] All 4 tabs are accessible
- [ ] Can upload a CSV file
- [ ] Can see data analysis results
- [ ] AI chat responds to messages
- [ ] Trends are loading

**If all checked - You're all set! 🚀**

---

## ⚡ Quick Commands Reference

```powershell
# Start backend
cd backend; .\venv\Scripts\Activate.ps1; python app.py

# Start frontend
cd frontend; npm run dev

# Install new Python package
cd backend; .\venv\Scripts\Activate.ps1; pip install package-name

# Install new npm package
cd frontend; npm install package-name

# Reset everything
cd backend; Remove-Item -Recurse -Force venv
cd frontend; Remove-Item -Recurse -Force node_modules
```

Happy coding! 🎯
