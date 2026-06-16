# ICFP Platform - Deployment Checklist

## Pre-Deployment Checklist

### Repository Preparation
- [ ] Push all code to GitHub repository
- [ ] Ensure `.gitignore` is properly configured
- [ ] Remove any sensitive data from code
- [ ] Update README with project description
- [ ] Add license file if needed

### Frontend Preparation
- [ ] Run `npm run build` locally - verify no errors
- [ ] Test all routes locally
- [ ] Verify API calls work with localhost backend
- [ ] Check for console errors
- [ ] Verify responsive design
- [ ] Test on different browsers

### Backend Preparation
- [ ] Test all API endpoints locally
- [ ] Verify database connections work
- [ ] Check for any hardcoded URLs
- [ ] Verify CORS configuration
- [ ] Test error handling
- [ ] Verify health check endpoint

---

## Phase 1: Frontend Deployment (Vercel)

### Account Setup
- [ ] Create Vercel account (or login)
- [ ] Connect GitHub account to Vercel
- [ ] Verify repository is accessible

### Deployment Steps
- [ ] Import repository to Vercel
- [ ] Select `frontend` folder as root directory
- [ ] Verify build command: `npm run build`
- [ ] Verify output directory: `.next`
- [ ] Configure environment variables:
  - [ ] `NEXT_PUBLIC_API_URL`: (placeholder for now)
- [ ] Click "Deploy"
- [ ] Wait for deployment to complete
- [ ] Note the deployment URL

### Post-Deployment Verification
- [ ] Visit deployment URL
- [ ] Verify homepage loads
- [ ] Check all routes:
  - [ ] `/dashboard`
  - [ ] `/analytics`
  - [ ] `/conversion`
  - [ ] `/fulfillment`
  - [ ] `/network`
  - [ ] `/admin`
- [ ] Check browser console for errors
- [ ] Test responsive design
- [ ] Verify no broken links

---

## Phase 2: Backend Deployment (Render)

### Account Setup
- [ ] Create Render account (or login)
- [ ] Connect GitHub account to Render
- [ ] Verify repository is accessible

### Database Setup
- [ ] Create PostgreSQL database on Render
- [ ] Note database name, user, and connection string
- [ ] Test database connection locally with credentials
- [ ] (Optional) Set up Neo4j database

### Backend Deployment Steps
- [ ] Create new Web Service on Render
- [ ] Connect GitHub repository
- [ ] Select `backend` folder as root directory
- [ ] Configure build command: `pip install -r requirements.txt`
- [ ] Configure start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- [ ] Configure environment variables:
  - [ ] `DATABASE_URL`: From PostgreSQL database
  - [ ] `NEO4J_URI`: Neo4j connection string (if using)
  - [ ] `NEO4J_USERNAME`: Neo4j username (if using)
  - [ ] `NEO4J_PASSWORD`: Neo4j password (if using)
  - [ ] `FRONTEND_URL`: (placeholder for now)
- [ ] Click "Create Web Service"
- [ ] Wait for deployment to complete
- [ ] Note the deployment URL

### Post-Deployment Verification
- [ ] Visit deployment URL
- [ ] Test health endpoint: `/health`
- [ ] Test all API endpoints:
  - [ ] `GET /`
  - [ ] `GET /dashboard-metrics`
  - [ ] `GET /warehouse-network`
  - [ ] `GET /agent-status`
  - [ ] `POST /predict-conversion`
  - [ ] `POST /predict-eta`
  - [ ] `GET /optimal-route`
  - [ ] `POST /supervisor`
- [ ] Check Render logs for errors
- [ ] Verify database connections

---

## Phase 3: Integration Configuration

### Update Frontend Environment Variables
- [ ] Go to Vercel Dashboard → Project Settings
- [ ] Navigate to Environment Variables
- [ ] Update `NEXT_PUBLIC_API_URL` with Render backend URL
- [ ] Redeploy frontend (or wait for auto-deploy)

### Update Backend CORS
- [ ] Update `backend/main.py` CORS configuration
- [ ] Add production frontend URL to `allow_origins`
- [ ] Push changes to GitHub
- [ ] Wait for Render to redeploy

### Test Integration
- [ ] Visit frontend deployment URL
- [ ] Test API calls from frontend to backend
- [ ] Check browser console for CORS errors
- [ ] Verify data loads correctly
- [ ] Test all dashboard modules

---

## Phase 4: Final Verification

### End-to-End Testing
- [ ] Test complete user flow
- [ ] Verify all pages load with real data
- [ ] Test error handling (stop backend temporarily)
- [ ] Verify fallback data works
- [ ] Test on mobile devices
- [ ] Test on different browsers

### Performance Check
- [ ] Check frontend load time
- [ ] Check API response times
- [ ] Verify no memory leaks
- [ ] Check for console warnings

### Security Check
- [ ] Verify no sensitive data in frontend code
- [ ] Check environment variables are not exposed
- [ ] Verify CORS is properly configured
- [ ] Check for XSS vulnerabilities
- [ ] Verify HTTPS is enforced

---

## Phase 5: Documentation & Submission

### Update Documentation
- [ ] Update README.md with live URLs
- [ ] Add deployment instructions to README
- [ ] Document environment variables
- [ ] Add troubleshooting section
- [ ] Include API documentation link

### Prepare Demo
- [ ] Record demo video
- [ ] Show all features working
- [ ] Demonstrate API integration
- [ ] Show error handling
- [ ] Upload video to YouTube/Vimeo

### Collect URLs
- [ ] Frontend URL: `_____________________`
- [ ] Backend URL: `_____________________`
- [ ] GitHub Repository: `_____________________`
- [ ] Demo Video: `_____________________`

### Final Checklist
- [ ] All deployment steps completed
- [ ] All tests passed
- [ ] Documentation updated
- [ ] Demo video recorded
- [ ] URLs collected
- [ ] Ready for submission

---

## Troubleshooting Notes

### Common Issues

**Frontend Issues:**
- Build fails: Check package.json and dependencies
- Pages not loading: Check environment variables
- API errors: Verify backend URL and CORS

**Backend Issues:**
- Deployment fails: Check requirements.txt and Python version
- Database errors: Verify connection string and credentials
- CORS errors: Update CORS configuration in main.py

**Integration Issues:**
- API calls failing: Check network tab in browser
- CORS errors: Verify both frontend and backend CORS config
- Data not loading: Check backend logs and API responses

---

## Contact Information

**Project Name:** Intelligent Commerce & Fulfillment Platform (ICFP)
**Frontend URL:** [To be filled after deployment]
**Backend URL:** [To be filled after deployment]
**GitHub Repository:** [To be filled after deployment]
**Demo Video:** [To be filled after recording]

---

## Deployment Timeline

- [ ] **Day 1:** Repository preparation and local testing
- [ ] **Day 2:** Frontend deployment to Vercel
- [ ] **Day 3:** Backend deployment to Render
- [ ] **Day 4:** Integration and testing
- [ ] **Day 5:** Final verification and documentation
- [ ] **Day 6:** Demo recording and submission

---

## Success Criteria

✅ Frontend deployed and accessible
✅ Backend deployed and accessible
✅ All API endpoints working
✅ Frontend-backend integration working
✅ Database connections working
✅ No console errors
✅ No CORS errors
✅ All features functional
✅ Documentation complete
✅ Demo video recorded
✅ Ready for project submission
