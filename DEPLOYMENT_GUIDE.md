# ICFP Platform - Deployment Guide

## Project Overview

**Frontend:** Next.js 16, React 19, TypeScript
**Backend:** FastAPI (Python)
**Database:** PostgreSQL + Neo4j
**Deployment:** Vercel (Frontend) + Render (Backend)

---

## Phase 1: Frontend Deployment (Vercel)

### Step 1: Prepare Frontend for Deployment

The following configuration files have been created:
- `frontend/vercel.json` - Vercel configuration
- `frontend/.env.production` - Production environment variables

### Step 2: Deploy to Vercel

**Option A: Via Vercel Dashboard**
1. Go to [vercel.com](https://vercel.com)
2. Sign up/login with GitHub
3. Click "Add New Project"
4. Import your GitHub repository
5. Select the `frontend` folder as root directory
6. Configure environment variables:
   - `NEXT_PUBLIC_API_URL`: Your backend URL (will add after backend deployment)
7. Click "Deploy"

**Option B: Via Vercel CLI**
```bash
npm install -g vercel
cd frontend
vercel
```

### Step 3: Configure Environment Variables

After deployment, go to Vercel Dashboard → Project Settings → Environment Variables:
```
NEXT_PUBLIC_API_URL=https://your-backend-url.onrender.com
```

### Step 4: Verify Deployment

- Check the deployment URL: `https://your-project.vercel.app`
- Verify all pages load correctly
- Check console for any errors

---

## Phase 2: Backend Deployment (Render)

### Step 1: Prepare Backend for Deployment

The following configuration files have been created:
- `backend/Dockerfile` - Docker configuration
- `backend/.env.production` - Production environment variables
- `backend/render.yaml` - Render configuration
- `backend/.dockerignore` - Docker ignore file

### Step 2: Deploy PostgreSQL Database on Render

1. Go to [render.com](https://render.com)
2. Sign up/login with GitHub
3. Click "New" → "PostgreSQL"
4. Name: `icfp-postgres`
5. Database: `icfp`
6. User: `icfp_user`
7. Region: Choose nearest region
8. Click "Create Database"
9. Save the connection string

### Step 3: Deploy Backend to Render

**Option A: Via Render Dashboard**
1. Go to Render Dashboard
2. Click "New" → "Web Service"
3. Connect your GitHub repository
4. Select the `backend` folder
5. Build Command: `pip install -r requirements.txt`
6. Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
7. Configure environment variables:
   - `DATABASE_URL`: From PostgreSQL database
   - `NEO4J_URI`: Your Neo4j connection string
   - `NEO4J_USERNAME`: Your Neo4j username
   - `NEO4J_PASSWORD`: Your Neo4j password
   - `FRONTEND_URL`: Your Vercel frontend URL
8. Click "Create Web Service"

**Option B: Using render.yaml**
1. Push the `render.yaml` file to your repository
2. Connect repository to Render
3. Render will automatically detect and deploy

### Step 4: Configure Environment Variables

Go to Render Dashboard → Service → Environment Variables:
```
DATABASE_URL=postgresql://icfp_user:password@your-postgres-host:5432/icfp
NEO4J_URI=bolt://your-neo4j-host:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=your-neo4j-password
FRONTEND_URL=https://your-frontend-domain.vercel.app
```

### Step 5: Update Backend CORS

Update `backend/main.py` to include your production frontend URL in CORS origins.

### Step 6: Verify Deployment

- Check the deployment URL: `https://your-backend.onrender.com`
- Test health endpoint: `https://your-backend.onrender.com/health`
- Test API endpoints: `https://your-backend.onrender.com/dashboard-metrics`

---

## Phase 3: Database Configuration

### PostgreSQL (Render)

Render automatically provides PostgreSQL with connection string.

### Neo4j (Optional)

**Option A: Neo4j Aura (Free Tier)**
1. Go to [neo4j.com/aura](https://neo4j.com/aura)
2. Sign up and create a free database
3. Get connection string
4. Add to Render environment variables

**Option B: Self-hosted Neo4j**
1. Deploy Neo4j on Render or Railway
2. Configure connection in environment variables

**Option C: Skip Neo4j**
The backend has fallback data, so Neo4j is optional for basic functionality.

---

## Phase 4: Post-Deployment Configuration

### Step 1: Update Frontend API URL

1. Go to Vercel Dashboard → Project Settings → Environment Variables
2. Update `NEXT_PUBLIC_API_URL` with your Render backend URL
3. Redeploy the frontend

### Step 2: Update Backend CORS

Update `backend/main.py`:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://your-frontend-domain.vercel.app",
        "http://localhost:3000"  # Keep for local development
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
```

### Step 3: Verify API Integration

Test the following:
- Frontend can reach backend
- API calls return data
- No CORS errors in browser console
- All dashboard modules load correctly

---

## Phase 5: Final Verification

### Checklist

- [ ] Frontend deployed on Vercel
- [ ] Backend deployed on Render
- [ ] PostgreSQL database connected
- [ ] Neo4j configured (optional)
- [ ] Environment variables configured
- [ ] CORS configured correctly
- [ ] Frontend API URL updated
- [ ] Backend CORS updated
- [ ] All API endpoints tested
- [ ] All frontend pages tested
- [ ] No console errors
- [ ] No CORS errors

### Test URLs

- Frontend: `https://your-frontend.vercel.app`
- Backend: `https://your-backend.onrender.com`
- Health Check: `https://your-backend.onrender.com/health`
- Dashboard Metrics: `https://your-backend.onrender.com/dashboard-metrics`

---

## Deployment Commands

### Frontend (Vercel CLI)
```bash
cd frontend
vercel --prod
```

### Backend (Render CLI)
```bash
# Render uses Git-based deployment
git push origin main
```

### Local Testing
```bash
# Backend
cd backend
python3 -m uvicorn main:app --reload

# Frontend
cd frontend
npm run dev
```

---

## Project Structure

```
ICFP/
├── frontend/
│   ├── app/              # Next.js app directory
│   ├── components/       # React components
│   ├── lib/              # Utilities and config
│   ├── public/           # Static assets
│   ├── vercel.json       # Vercel configuration
│   ├── .env.production   # Production environment variables
│   ├── .env.example      # Environment variable template
│   ├── package.json      # Dependencies
│   └── next.config.js    # Next.js configuration
│
├── backend/
│   ├── agents/           # AI agents
│   ├── models/           # ML models
│   ├── tools/            # Utility tools
│   ├── database/         # Database connections
│   ├── graph/            # Graph database
│   ├── main.py           # FastAPI application
│   ├── Dockerfile        # Docker configuration
│   ├── render.yaml       # Render configuration
│   ├── .env.production   # Production environment variables
│   ├── .env.example      # Environment variable template
│   ├── .dockerignore     # Docker ignore file
│   └── requirements.txt   # Python dependencies
│
└── DEPLOYMENT_GUIDE.md   # This file
```

---

## Next Steps

1. **Deploy Frontend to Vercel**
2. **Deploy PostgreSQL to Render**
3. **Deploy Backend to Render**
4. **Configure Neo4j (optional)**
5. **Update environment variables**
6. **Verify all connections**
7. **Test all features**
8. **Prepare demo video**
9. **Update README with live URLs**
