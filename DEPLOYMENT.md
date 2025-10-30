# 🚀 Deployment Guide - InsightSphere

## ✅ Pre-Deployment Changes Complete

All necessary files have been created and configured for deployment:

### Backend Files Created:
- ✅ `Procfile` - For Render/Railway deployment
- ✅ `runtime.txt` - Python version specification
- ✅ `render.yaml` - Render configuration
- ✅ `railway.json` - Railway configuration
- ✅ Updated `app.py` with production CORS
- ✅ Updated `requirements.txt` with gunicorn
- ✅ Updated `vector_store.py` for persistent storage

### Frontend Files Created:
- ✅ `vercel.json` - Vercel deployment configuration
- ✅ `src/lib/api.ts` - API helper functions
- ✅ Updated `.env.local.example` with production URLs

---

## 🌐 Deployment Options (Free Tier)

### **Option 1: Vercel + Render** ⭐ RECOMMENDED

#### **Step 1: Deploy Backend to Render**

1. **Go to [Render.com](https://render.com)** and sign up/login

2. **Click "New +" → "Web Service"**

3. **Connect GitHub Repository**
   - Authorize Render to access your GitHub
   - Select your InsightSphere repository

4. **Configure Service**:
   ```
   Name: insightsphere-backend
   Region: Oregon (or closest to you)
   Branch: main
   Root Directory: backend
   Environment: Python 3
   Build Command: pip install --upgrade pip && pip install -r requirements.txt && python setup.py
   Start Command: gunicorn app:app --timeout 120 --workers 2
   Instance Type: Free
   ```

5. **Add Environment Variables** (in Render dashboard):
   ```
   FLASK_ENV=production
   FRONTEND_URL=https://your-app.vercel.app (update after deploying frontend)
   GITHUB_TOKEN=your_github_token
   REDDIT_CLIENT_ID=your_id_here
   REDDIT_CLIENT_SECRET=your_secret_here
   EMBEDDING_MODEL=all-MiniLM-L6-v2
   LLM_MODEL=distilgpt2
   DATA_PATH=/opt/render/project/src/data
   ```

6. **Click "Create Web Service"**
   - First deployment takes 10-15 minutes (downloading models)
   - Copy your backend URL: `https://insightsphere-backend.onrender.com`

#### **Step 2: Deploy Frontend to Vercel**

1. **Install Vercel CLI** (if not already):
   ```powershell
   npm install -g vercel
   ```

2. **Deploy from frontend directory**:
   ```powershell
   cd frontend
   vercel
   ```

3. **Follow prompts**:
   - Set up and deploy? **Y**
   - Which scope? Select your account
   - Link to existing project? **N**
   - Project name? **insightsphere** (or your choice)
   - Directory? **./frontend** or **.** (if already in frontend folder)
   - Override settings? **N**

4. **Set Environment Variable in Vercel**:
   - Go to [Vercel Dashboard](https://vercel.com/dashboard)
   - Select your project
   - Go to **Settings → Environment Variables**
   - Add:
     ```
     Key: NEXT_PUBLIC_API_URL
     Value: https://insightsphere-backend.onrender.com
     ```
   - Click **Save**

5. **Redeploy** to apply environment variables:
   ```powershell
   vercel --prod
   ```

6. **Copy your frontend URL**: `https://insightsphere.vercel.app`

#### **Step 3: Update Backend CORS**

1. Go back to **Render Dashboard**
2. Select your backend service
3. Go to **Environment**
4. Update `FRONTEND_URL` to your Vercel URL:
   ```
   FRONTEND_URL=https://insightsphere.vercel.app
   ```
5. Click **Save Changes** (this will redeploy)

---

### **Option 2: Vercel + Railway**

#### **Step 1: Deploy Backend to Railway**

1. **Go to [Railway.app](https://railway.app)** and sign up/login

2. **Click "New Project" → "Deploy from GitHub repo"**

3. **Configure Project**:
   - Select your repository
   - Root directory: `backend`
   - Click **Deploy**

4. **Add Environment Variables**:
   - Click on your service
   - Go to **Variables** tab
   - Add all environment variables from your `.env` file

5. **Add Start Command**:
   - Go to **Settings**
   - Custom Start Command: `gunicorn app:app --timeout 120 --workers 2`

6. **Generate Domain**:
   - Go to **Settings → Networking**
   - Click **Generate Domain**
   - Copy URL: `https://insightsphere-backend.up.railway.app`

#### **Step 2: Deploy Frontend to Vercel**
Same as Option 1, Step 2 above.

---

## 🔧 Post-Deployment Configuration

### **1. Test Backend Endpoints**

Visit: `https://your-backend.onrender.com/`
Should return:
```json
{
  "name": "InsightSphere API",
  "version": "1.0.0",
  "status": "online"
}
```

### **2. Test Frontend**

Visit: `https://your-app.vercel.app`
Should load the InsightSphere UI

### **3. Test Full Integration**

1. Upload a CSV file in Data Insight tab
2. Check if API calls work
3. Try AI Chat
4. View Trends

---

## 🚨 Common Deployment Issues & Fixes

### **Issue 1: CORS Errors**

**Error**: "Access-Control-Allow-Origin" error in browser console

**Fix**:
1. Verify `FRONTEND_URL` in Render matches your Vercel URL exactly
2. Redeploy backend after updating
3. Clear browser cache

### **Issue 2: Backend Sleeping (Render Free Tier)**

**Symptom**: First request takes 30+ seconds

**This is normal**: Free tier sleeps after 15 minutes of inactivity
- No fix available on free tier
- Upgrade to paid tier for always-on service

### **Issue 3: Model Download Timeout**

**Error**: Build fails or times out during setup

**Fix**:
1. In Render, increase timeout in `render.yaml`:
   ```yaml
   startCommand: "gunicorn app:app --timeout 300 --workers 1"
   ```

### **Issue 4: Out of Memory**

**Error**: Application crashes or fails to start

**Fix**:
1. Reduce workers in Procfile:
   ```
   web: gunicorn app:app --timeout 120 --workers 1
   ```
2. Consider using Railway (better free tier memory)

### **Issue 5: Environment Variables Not Loading**

**Fix**:
1. Verify variables are set in platform dashboard
2. Restart/redeploy service
3. Check variable names match exactly

---

## 📊 Platform Comparison

| Feature | Render | Railway | Hugging Face Spaces |
|---------|--------|---------|---------------------|
| Free hours/month | 750 hrs | ~500 hrs ($5 credit) | Unlimited |
| RAM | 512 MB | 512 MB | 16 GB |
| Cold starts | ~30 sec | ~10 sec | ~30 sec |
| Auto-sleep | 15 min inactivity | Based on usage | Yes |
| Best for | Production apps | Dev/staging | ML demos |

---

## 🎯 Quick Deployment Commands

### **Deploy to Vercel (Frontend)**
```powershell
cd frontend
vercel --prod
```

### **Update Frontend Environment**
```powershell
# In Vercel dashboard
# Settings → Environment Variables
# NEXT_PUBLIC_API_URL = https://your-backend.onrender.com
```

### **Monitor Render Deployment**
```
# Go to Render dashboard → Logs
# Watch for "Listening on 0.0.0.0:5000"
```

---

## ✅ Deployment Checklist

### Before Deployment:
- [x] All files created
- [x] CORS configured
- [x] Environment variables documented
- [x] Procfile created
- [x] Gunicorn added to requirements.txt

### Backend Deployment (Render/Railway):
- [ ] Create new web service
- [ ] Connect GitHub repository
- [ ] Set root directory to `backend`
- [ ] Add all environment variables
- [ ] Wait for successful deployment
- [ ] Copy backend URL
- [ ] Test: `https://your-backend.onrender.com/health`

### Frontend Deployment (Vercel):
- [ ] Install Vercel CLI
- [ ] Run `vercel` in frontend directory
- [ ] Add `NEXT_PUBLIC_API_URL` environment variable
- [ ] Redeploy with `vercel --prod`
- [ ] Copy frontend URL
- [ ] Test: Open URL in browser

### Final Configuration:
- [ ] Update `FRONTEND_URL` in backend environment
- [ ] Redeploy backend
- [ ] Test full application
- [ ] Upload test data
- [ ] Verify all tabs work
- [ ] Check API calls in browser DevTools

---

## 🎉 You're Ready to Deploy!

### **Recommended Path**:
1. ✅ Deploy backend to **Render** first
2. ✅ Get backend URL
3. ✅ Deploy frontend to **Vercel**
4. ✅ Update CORS settings
5. ✅ Test everything

### **Estimated Time**:
- Backend: 15-20 minutes (first time)
- Frontend: 5 minutes
- Total: ~25 minutes

---

## 📞 Support

If you encounter issues:
1. Check Render/Vercel logs
2. Verify all environment variables
3. Test API endpoints directly
4. Check browser console for errors

---

**Good luck with your deployment! 🚀**
