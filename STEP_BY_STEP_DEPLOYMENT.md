# ICFP Platform - Complete Step-by-Step Deployment Guide

## Prerequisites

- GitHub repository with complete source code
- Vercel account (free tier works)
- Render account (free tier works)
- All code committed and pushed to GitHub

---

## Phase 1: Frontend Deployment (Vercel)

### Step 1: Connect GitHub to Vercel

1. Go to [vercel.com](https://vercel.com)
2. Click "Sign Up" or "Login"
3. Choose "Continue with GitHub"
4. Authorize Vercel to access your GitHub repositories
5. Click "Continue" to proceed

### Step 2: Import Repository to Vercel

1. Click "Add New" → "Project"
2. Find your repository: `Intelligent Commerce & Fulfillment Platform (ICFP)`
3. Click "Import"

### Step 3: Configure Frontend Deployment Settings

**IMPORTANT: Select the correct root directory**

1. In "Root Directory" field, type: `frontend`
2. Click the folder icon to verify it shows the frontend folder contents

**Framework Preset:**
- Framework: `Next.js`
- This should be auto-detected

**Build Settings:**
- Build Command: `npm run build`
- Output Directory: `.next`
- Install Command: `npm install`
- Dev Command: `npm run dev`

**Environment Variables:**
- Click "Environment Variables"
- Add variable:
  - Name: `NEXT_PUBLIC_API_URL`
  - Value: `https://your-backend-url.onrender.com` (placeholder, will update later)
  - Environment: `Production`, `Preview`, `Development`

### Step 4: Deploy Frontend

1. Click "Deploy"
2. Wait for deployment to complete (typically 1-2 minutes)
3. Note the deployment URL: `https://your-project-name.vercel.app`
4. Click the URL to verify the site loads

### Step 5: Verify Frontend Deployment

1. Visit your Vercel URL
2. Check that the homepage loads
3. Navigate to all pages:
   - `/dashboard`
   - `/analytics`
   - `/conversion`
   - `/fulfillment`
   - `/network`
   - `/admin`
4. Pages should load but may show "Failed to fetch" errors (expected until backend is deployed)

### Common Vercel Issues & Solutions

**Issue: Build fails with "Module not found"**
- Solution: Check that `package.json` is in the `frontend` folder
- Solution: Verify root directory is set to `frontend`

**Issue: Deployment shows 404**
- Solution: Check that `next.config.js` exists in frontend folder
- Solution: Verify build output directory is `.next`

**Issue: Environment variables not working**
- Solution: Ensure variable name starts with `NEXT_PUBLIC_`
- Solution: Redeploy after adding environment variables

**Issue: "Working tree clean" when trying to commit**
- The files I created are already in your repository
- No additional commit needed for deployment

---

## Phase 2: Backend Deployment (Render)

### Step 1: Connect GitHub to Render

1. Go to [render.com](https://render.com)
2. Click "Sign Up" or "Login"
3. Choose "Continue with GitHub"
4. Authorize Render to access your GitHub repositories

### Step 2: Create PostgreSQL Database

1. Click "New" → "PostgreSQL"
2. Fill in the form:
   - Name: `icfp-postgres`
   - Database: `icfp`
   - User: `icfp_user`
   - Region: Choose region closest to you (e.g., Oregon, Frankfurt)
   - PostgreSQL Version: `15` (or latest)
3. Click "Create Database"
4. Wait for database to be created (2-3 minutes)
5. **IMPORTANT**: Copy the Internal Database URL from the dashboard
   - Format: `postgresql://icfp_user:password@dpg-xxxxx.oregon-postgres.render.com:5432/icfp`

### Step 3: Create Backend Web Service

1. Click "New" → "Web Service"
2. Connect your GitHub repository
3. Find your repository: `Intelligent Commerce & Fulfillment Platform (ICFP)`
4. Click "Connect"

### Step 4: Configure Backend Service Settings

**IMPORTANT: Select the correct root directory**

1. In "Root Directory" field, type: `backend`
2. Click the folder icon to verify it shows the backend folder contents

**Runtime:**
- Runtime: `Python`
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

**Environment Variables:**
Click "Environment Variables" and add:

1. `DATABASE_URL`
   - Value: Paste the PostgreSQL Internal Database URL from Step 2
   - Example: `postgresql://icfp_user:xxxxx@dpg-xxxxx.oregon-postgres.render.com:5432/icfp`

2. `FRONTEND_URL`
   - Value: Your Vercel frontend URL (from Phase 1)
   - Example: `https://your-project-name.vercel.app`

3. `NEO4J_URI` (Optional - can skip if not using Neo4j)
   - Value: `bolt://localhost:7687` (placeholder)
   - Or leave empty if not using Neo4j

4. `NEO4J_USERNAME` (Optional)
   - Value: `neo4j`

5. `NEO4J_PASSWORD` (Optional)
   - Value: Your Neo4j password

### Step 5: Deploy Backend

1. Click "Create Web Service"
2. Wait for deployment to complete (3-5 minutes)
3. Note the service URL: `https://icfp-backend.onrender.com` (or similar)
4. Click the URL to verify

### Step 6: Verify Backend Deployment

1. Visit your Render backend URL
2. Test health endpoint: `https://your-backend.onrender.com/health`
   - Should return: `{"status": "healthy", "service": "ICFP Backend API", "version": "1.0.0"}`
3. Test dashboard metrics: `https://your-backend.onrender.com/dashboard-metrics`
4. Test warehouse network: `https://your-backend.onrender.com/warehouse-network`

### Common Render Issues & Solutions

**Issue: Build fails with "Module not found"**
- Solution: Check that `requirements.txt` is in the `backend` folder
- Solution: Verify root directory is set to `backend`

**Issue: "Port already in use" error**
- Solution: Ensure start command uses `$PORT` variable: `uvicorn main:app --host 0.0.0.0 --port $PORT`

**Issue: Database connection refused**
- Solution: Verify DATABASE_URL is correct
- Solution: Check PostgreSQL database is in "Available" status
- Solution: Test connection string locally first

**Issue: Service keeps restarting**
- Solution: Check Render logs for Python errors
- Solution: Verify all dependencies are in requirements.txt
- Solution: Check for missing ML model files

---

## Phase 3: Frontend + Backend Integration

### Step 1: Update Frontend Environment Variable

1. Go to Vercel Dashboard
2. Select your project
3. Go to "Settings" → "Environment Variables"
4. Find `NEXT_PUBLIC_API_URL`
5. Update the value to your Render backend URL:
   - Example: `https://icfp-backend.onrender.com`
6. Select all environments (Production, Preview, Development)
7. Click "Save"

### Step 2: Redeploy Frontend

1. Go to "Deployments" tab in Vercel
2. Click the three dots next to latest deployment
3. Click "Redeploy"
4. Wait for redeployment to complete

### Step 3: Verify Integration

1. Visit your Vercel frontend URL
2. Navigate to `/dashboard`
3. Check browser console (F12) for any errors
4. Verify data loads from backend
5. Test all pages:
   - Dashboard should show metrics
   - Conversion should work
   - Fulfillment should work
   - Network should load
   - Analytics should show data
   - Admin should show agent status

### Step 4: Test API Communication

Open browser DevTools (F12) → Network tab:

1. Look for API calls to your backend
2. Verify status codes are 200
3. Check response data is correct
4. No CORS errors in console

---

## Phase 4: Final Verification Checklist

### Frontend Verification

- [ ] Homepage loads at Vercel URL
- [ ] Dashboard page loads and shows data
- [ ] Analytics page loads and shows charts
- [ ] Conversion page loads and form works
- [ ] Fulfillment page loads and form works
- [ ] Network page loads and graph displays
- [ ] Admin page loads and shows agent status
- [ ] No console errors
- [ ] No "Failed to fetch" errors
- [ ] Responsive design works on mobile

### Backend Verification

- [ ] Backend URL is accessible
- [ ] Health endpoint returns 200: `https://your-backend.onrender.com/health`
- [ ] Dashboard metrics endpoint works: `/dashboard-metrics`
- [ ] Warehouse network endpoint works: `/warehouse-network`
- [ ] Agent status endpoint works: `/agent-status`
- [ ] Predict conversion endpoint works: `/predict-conversion`
- [ ] Predict ETA endpoint works: `/predict-eta`
- [ ] Optimal route endpoint works: `/optimal-route`
- [ ] Supervisor endpoint works: `/supervisor`
- [ ] No errors in Render logs

### Integration Verification

- [ ] Frontend can reach backend
- [ ] API calls return data
- [ ] No CORS errors in browser console
- [ ] All dashboard modules load correctly
- [ ] Forms submit successfully
- [ ] Data displays correctly in UI

---

## Phase 5: Troubleshooting Section

### Vercel Deployment Issues

**Issue: "Build failed" error**

**Symptoms:**
- Deployment fails during build step
- Error about missing dependencies

**Solutions:**
1. Check that `package.json` exists in `frontend` folder
2. Verify root directory is set to `frontend`
3. Run `npm install` locally to test
4. Check Vercel build logs for specific error
5. Ensure Node.js version is compatible (Next.js 16 needs Node.js 18+)

**Commands to test locally:**
```bash
cd frontend
npm install
npm run build
```

---

**Issue: "404 Not Found" after deployment**

**Symptoms:**
- Site shows 404 error
- Pages not found

**Solutions:**
1. Check that `next.config.js` exists
2. Verify output directory is `.next`
3. Check that pages are in `app/` directory
4. Verify root directory is correct
5. Redeploy after fixing

---

**Issue: Environment variables not working**

**Symptoms:**
- Default values being used
- Configuration not updating

**Solutions:**
1. Ensure variable name starts with `NEXT_PUBLIC_`
2. Check variable is set for all environments
3. Redeploy after adding variables
4. Verify variable name matches exactly (case-sensitive)
5. Check Vercel dashboard → Settings → Environment Variables

---

### Render Deployment Issues

**Issue: "Build failed" error**

**Symptoms:**
- Deployment fails during pip install
- Error about missing Python packages

**Solutions:**
1. Check that `requirements.txt` exists in `backend` folder
2. Verify root directory is set to `backend`
3. Test locally: `pip install -r requirements.txt`
4. Check Render build logs for specific error
5. Ensure Python version is 3.9+

**Commands to test locally:**
```bash
cd backend
pip install -r requirements.txt
python3 -m uvicorn main:app --reload
```

---

**Issue: "Port already in use" error**

**Symptoms:**
- Service fails to start
- Error about port binding

**Solutions:**
1. Ensure start command uses `$PORT` variable
2. Correct start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
3. Don't hardcode port number
4. Redeploy after fixing

---

**Issue: Database connection refused**

**Symptoms:**
- "Connection refused" errors
- Database not accessible

**Solutions:**
1. Verify DATABASE_URL is correct
2. Check PostgreSQL database status in Render
3. Test connection string locally:
```bash
psql $DATABASE_URL
```
4. Ensure database is in "Available" state
5. Check for typos in connection string

**Connection String Format:**
```
postgresql://username:password@host:port/database
```

---

**Issue: Service keeps restarting**

**Symptoms:**
- Service status shows "Deployed" but keeps restarting
- Logs show crash errors

**Solutions:**
1. Check Render logs for Python stack traces
2. Verify all dependencies in requirements.txt
3. Check for missing ML model files (*.pkl)
4. Test start command locally
5. Check for memory issues (free tier has 512MB limit)

---

### CORS Issues

**Issue: "CORS policy" errors in browser**

**Symptoms:**
- Browser console shows CORS errors
- API calls blocked
- "Access-Control-Allow-Origin" errors

**Solutions:**
1. Update `backend/main.py` CORS configuration
2. Add frontend URL to `allow_origins`
3. Push changes to GitHub
4. Wait for Render to redeploy
5. Clear browser cache

**Code fix in `backend/main.py`:**
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://your-frontend.vercel.app",
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
```

---

### Environment Variable Issues

**Issue: Environment variables not loading**

**Symptoms:**
- Default values being used
- Configuration not updating

**Solutions:**
1. Verify variable names match exactly
2. Check variable is set for correct environment
3. Redeploy after changing variables
4. Check platform-specific prefixes:
   - Vercel: `NEXT_PUBLIC_` for frontend
   - Render: No prefix needed for backend
5. Test locally with same variables

---

### API Connection Issues

**Issue: "Failed to fetch" errors**

**Symptoms:**
- Frontend can't reach backend
- Network errors in browser
- Data not loading

**Solutions:**
1. Test backend URL directly in browser
2. Check backend is running and accessible
3. Verify NEXT_PUBLIC_API_URL is correct
4. Check for CORS errors
5. Test with curl:
```bash
curl https://your-backend.onrender.com/health
```

---

### Build Errors

**Issue: TypeScript compilation errors**

**Symptoms:**
- Build fails with TypeScript errors
- Type mismatches

**Solutions:**
1. Check TypeScript errors locally: `npm run build`
2. Fix type errors in code
3. Update type definitions if needed
4. Ensure all imports are correct
5. Check for missing type packages

---

**Issue: Module not found errors**

**Symptoms:**
- Build fails with "Module not found"
- Import errors

**Solutions:**
1. Check package.json for all dependencies
2. Run `npm install` locally
3. Verify imports are correct
4. Check file paths are accurate
5. Ensure all files exist

---

### 404 Errors

**Issue: API endpoints return 404**

**Symptoms:**
- Backend returns 404 for endpoints
- Routes not found

**Solutions:**
1. Verify endpoint paths are correct
2. Check backend logs for routing errors
3. Test endpoints locally
4. Verify FastAPI routes are defined
5. Check for typos in endpoint URLs

---

### 500 Errors

**Issue: API endpoints return 500**

**Symptoms:**
- Backend returns 500 Internal Server Error
- Server crashes

**Solutions:**
1. Check Render logs for Python errors
2. Test endpoints locally
3. Check for missing dependencies
4. Verify database connections
5. Check for unhandled exceptions

---

## Quick Reference Commands

### Test Backend Locally
```bash
cd backend
pip install -r requirements.txt
python3 -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Test Frontend Locally
```bash
cd frontend
npm install
npm run dev
```

### Test Backend Endpoints
```bash
# Health check
curl https://your-backend.onrender.com/health

# Dashboard metrics
curl https://your-backend.onrender.com/dashboard-metrics

# Warehouse network
curl https://your-backend.onrender.com/warehouse-network
```

### Test Database Connection
```bash
psql $DATABASE_URL
```

---

## Deployment URLs Template

After deployment, fill in these URLs:

**Frontend (Vercel):**
```
URL: https://your-project-name.vercel.app
```

**Backend (Render):**
```
URL: https://your-backend-name.onrender.com
Health: https://your-backend-name.onrender.com/health
API Docs: https://your-backend-name.onrender.com/docs
```

**Database (Render PostgreSQL):**
```
Internal URL: postgresql://user:pass@host:5432/icfp
External URL: postgresql://user:pass@host:5432/icfp
```

---

## Success Criteria

✅ Frontend deployed on Vercel and accessible
✅ Backend deployed on Render and accessible
✅ PostgreSQL database connected
✅ All API endpoints responding correctly
✅ Frontend-backend integration working
✅ No CORS errors
✅ No console errors
✅ All pages loading with data
✅ Forms working correctly
✅ Dashboard modules functional

---

## Next Steps After Deployment

1. **Update README.md** with live URLs
2. **Record demo video** showing all features
3. **Test on mobile devices** for responsiveness
4. **Monitor Render logs** for any issues
5. **Set up monitoring** (optional)
6. **Prepare project submission** with:
   - Live demo link
   - Backend API link
   - GitHub repository link
   - Demo video link
   - Deployment documentation

---

## Support Resources

**Vercel Documentation:**
- https://vercel.com/docs
- https://vercel.com/support

**Render Documentation:**
- https://render.com/docs
- https://render.com/support

**Project Documentation:**
- DEPLOYMENT_GUIDE.md
- DEPLOYMENT_CHECKLIST.md
- TROUBLESHOOTING.md
- README.md
