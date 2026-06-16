# ICFP Platform - Troubleshooting Guide

## Common Deployment Issues and Solutions

---

## Frontend Issues (Vercel)

### Issue: Build Fails on Vercel

**Symptoms:**
- Deployment fails during build step
- Error messages about missing dependencies
- TypeScript compilation errors

**Solutions:**
1. Check `package.json` for all dependencies
2. Run `npm install` locally to verify
3. Run `npm run build` locally to reproduce error
4. Check Vercel build logs for specific error
5. Ensure Node.js version is compatible (Next.js 16 requires Node.js 18+)

**Commands:**
```bash
cd frontend
npm install
npm run build
```

---

### Issue: Pages Not Loading After Deployment

**Symptoms:**
- White screen or 404 errors
- Pages load but show no data
- Console errors about missing components

**Solutions:**
1. Check Vercel deployment logs
2. Verify environment variables are set
3. Check if API_BASE_URL is correct
4. Test API endpoints directly
5. Check browser console for errors

**Debug Steps:**
```bash
# Check environment variables in Vercel Dashboard
# Verify NEXT_PUBLIC_API_URL is set correctly
```

---

### Issue: API Calls Failing from Frontend

**Symptoms:**
- "Failed to fetch" errors in console
- Network errors in browser DevTools
- Data not loading on pages

**Solutions:**
1. Verify backend is deployed and running
2. Check NEXT_PUBLIC_API_URL environment variable
3. Test backend URL directly in browser
4. Check for CORS errors
5. Verify backend CORS configuration

**Debug Steps:**
```bash
# Test backend directly
curl https://your-backend.onrender.com/health

# Check browser console for CORS errors
# Check Network tab in DevTools
```

---

## Backend Issues (Render)

### Issue: Deployment Fails on Render

**Symptoms:**
- Build fails during pip install
- Error about missing Python packages
- Module import errors

**Solutions:**
1. Check `requirements.txt` is complete
2. Verify Python version (Render uses Python 3.9+)
3. Test locally with Docker
4. Check Render build logs
5. Ensure all dependencies are compatible

**Commands:**
```bash
cd backend
docker build -t icfp-backend .
docker run -p 8000:8000 icfp-backend
```

---

### Issue: Database Connection Errors

**Symptoms:**
- "Connection refused" errors
- PostgreSQL connection timeouts
- Database not accessible

**Solutions:**
1. Verify DATABASE_URL is correct
2. Check if PostgreSQL database is running
3. Test connection string locally
4. Check Render database status
5. Verify database credentials

**Debug Steps:**
```bash
# Test database connection locally
psql $DATABASE_URL

# Check Render database dashboard
# Verify database is in "Available" state
```

---

### Issue: CORS Errors

**Symptoms:**
- Browser console shows CORS errors
- API calls blocked by browser
- "Access-Control-Allow-Origin" errors

**Solutions:**
1. Update `backend/main.py` CORS configuration
2. Add frontend URL to `allow_origins`
3. Redeploy backend after changes
4. Verify frontend URL is correct
5. Check for typos in URLs

**Code Fix:**
```python
# backend/main.py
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

### Issue: API Endpoints Not Responding

**Symptoms:**
- 504 Gateway Timeout errors
- 500 Internal Server errors
- Endpoints returning errors

**Solutions:**
1. Check Render logs for errors
2. Verify all dependencies are installed
3. Check for missing ML model files
4. Test endpoints locally
5. Check database connections

**Debug Steps:**
```bash
# Test health endpoint
curl https://your-backend.onrender.com/health

# Check Render logs in dashboard
# Look for Python stack traces
```

---

## Integration Issues

### Issue: Frontend Cannot Connect to Backend

**Symptoms:**
- API calls failing from frontend
- Network errors in browser
- Data not loading

**Solutions:**
1. Verify backend URL is correct
2. Check CORS configuration on backend
3. Test backend URL directly
4. Check browser console for errors
5. Verify environment variables

**Debug Steps:**
```bash
# Test backend health
curl https://your-backend.onrender.com/health

# Test specific endpoint
curl https://your-backend.onrender.com/dashboard-metrics

# Check browser Network tab
# Look for failed requests
```

---

### Issue: Environment Variables Not Working

**Symptoms:**
- Default values being used instead of env vars
- Configuration not updating
- Hardcoded values still in use

**Solutions:**
1. Verify environment variables are set in dashboard
2. Check variable names match exactly
3. Redeploy after changing variables
4. Check for typos in variable names
5. Verify platform-specific prefix (NEXT_PUBLIC_ for Vercel)

**Debug Steps:**
```bash
# Vercel: Check Project Settings → Environment Variables
# Render: Check Service → Environment Variables
# Ensure variables are set for correct environment (production)
```

---

## Database Issues

### Issue: PostgreSQL Connection Refused

**Symptoms:**
- "Connection refused" errors
- Database not accessible
- Fallback data being used

**Solutions:**
1. Verify PostgreSQL is running on Render
2. Check DATABASE_URL format
3. Test connection locally
4. Check database status in Render
5. Verify database credentials

**Connection String Format:**
```
postgresql://username:password@host:port/database
```

---

### Issue: Neo4j Connection Errors

**Symptoms:**
- Neo4j connection failures
- Graph data not loading
- Fallback data being used

**Solutions:**
1. Verify Neo4j is running
2. Check NEO4J_URI format
3. Test connection locally
4. Verify Neo4j credentials
5. Note: Neo4j is optional, fallback data will work

**Connection String Format:**
```
bolt://username:password@host:7687
```

---

## Performance Issues

### Issue: Slow API Response Times

**Symptoms:**
- Pages loading slowly
- API calls taking long time
- Poor user experience

**Solutions:**
1. Check Render service logs
2. Verify database query performance
3. Check for memory leaks
4. Consider upgrading Render plan
5. Implement caching if needed

**Debug Steps:**
```bash
# Check Render metrics
# Look for high CPU/memory usage
# Check database query times
```

---

### Issue: Frontend Build Time Too Long

**Symptoms:**
- Vercel builds taking too long
- Deployment delays
- Timeout errors

**Solutions:**
1. Optimize dependencies
2. Remove unused packages
3. Use Next.js build caching
4. Consider using Vercel Pro plan
5. Split build if needed

---

## Security Issues

### Issue: Environment Variables Exposed

**Symptoms:**
- Secrets visible in browser
- API keys in frontend code
- Security vulnerabilities

**Solutions:**
1. Never put secrets in frontend code
2. Use environment variables for sensitive data
3. Use NEXT_PUBLIC_ prefix only for non-sensitive data
4. Keep backend secrets on server
5. Rotate compromised credentials

---

### Issue: CORS Misconfiguration

**Symptoms:**
- Unauthorized access possible
- Security vulnerabilities
- CORS errors

**Solutions:**
1. Only allow specific origins
2. Don't use "*" in production
3. Validate requests on backend
4. Use authentication for sensitive endpoints
5. Regular security audits

---

## Platform-Specific Issues

### Vercel-Specific

**Issue: Automatic Deployment Not Working**
- Check GitHub webhook configuration
- Verify repository is connected
- Check branch settings in Vercel

**Issue: Custom Domain Not Working**
- Verify DNS settings
- Check SSL certificate status
- Wait for DNS propagation

---

### Render-Specific

**Issue: Service Keeps Restarting**
- Check logs for crash reasons
- Verify start command is correct
- Check for memory issues
- Ensure port uses $PORT variable

**Issue: Database Not Connecting**
- Verify database is in same region
- Check network settings
- Test connection string format

---

## Getting Help

### Debug Resources

**Vercel:**
- Dashboard: https://vercel.com/dashboard
- Logs: Project → Deployments → Select deployment → View Logs
- Support: https://vercel.com/support

**Render:**
- Dashboard: https://dashboard.render.com
- Logs: Service → Logs
- Support: https://render.com/support

**Local Testing:**
```bash
# Frontend
cd frontend
npm run dev

# Backend
cd backend
python3 -m uvicorn main:app --reload
```

### Useful Commands

```bash
# Test backend health
curl https://your-backend.onrender.com/health

# Test specific endpoint
curl https://your-backend.onrender.com/dashboard-metrics

# Check frontend build
cd frontend
npm run build

# Check backend dependencies
cd backend
pip install -r requirements.txt

# Test database connection
psql $DATABASE_URL
```

---

## Prevention Tips

1. **Always test locally first** before deploying
2. **Use environment variables** for all configuration
3. **Check logs regularly** for issues
4. **Monitor performance** after deployment
5. **Keep dependencies updated** for security
6. **Use version control** for all changes
7. **Document changes** for future reference
8. **Test on multiple browsers** for compatibility
9. **Monitor error rates** in production
10. **Have rollback plan** ready for emergencies

---

## Emergency Procedures

### Rollback Deployment

**Vercel:**
1. Go to Deployments
2. Select previous successful deployment
3. Click "Promote to Production"

**Render:**
1. Push previous commit to main
2. Render will auto-deploy
3. Or use manual deploy in dashboard

### Emergency Shutdown

**Render:**
1. Go to Service → Settings
2. Click "Suspend Service"

**Vercel:**
1. Go to Project → Settings
2. Click "Pause Deployments"

---

## Contact & Support

If issues persist:
1. Check platform documentation
2. Review error logs thoroughly
3. Search for similar issues online
4. Contact platform support
5. Consult community forums

**Project Documentation:**
- DEPLOYMENT_GUIDE.md
- DEPLOYMENT_CHECKLIST.md
- README.md
