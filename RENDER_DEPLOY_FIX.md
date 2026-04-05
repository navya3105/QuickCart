# URGENT: Fix Database Connection Error

## The Problem
Your Render deployment has a DATABASE_URL pointing to a deleted database:
`dpg-d50o9ge3jp1c73a9n9kg-a`

## Solution: Delete & Recreate (Easiest)

### Step 1: Delete Existing Services
1. Go to https://dashboard.render.com/
2. **Delete the web service** (ecommerce-app or similar)
3. **Delete any old PostgreSQL database** that's not working

### Step 2: Deploy Using Blueprint (render.yaml)
1. In Render Dashboard, click **"New +"** → **"Blueprint"**
2. Connect your GitHub repository: `ecommerce`
3. Render will read `render.yaml` and create:
   - PostgreSQL database (ecommerce-postgres)
   - Web service (ecommerce-app)
   - Automatically link them

4. Click **"Apply"** to create both services

### Step 3: Wait for Deployment
- Database creation: ~2 minutes
- Build & Deploy: ~5-10 minutes
- Check logs for success

---

## Alternative: Fix Existing Service Manually

If you want to keep your current service:

### Step 1: Create New PostgreSQL Database
1. Go to Render Dashboard → **New +** → **PostgreSQL**
2. Settings:
   - Name: `ecommerce-postgres`
   - Database: `ecommerce_db`
   - User: `ecommerce_user`
   - Region: Same as your web service
   - Plan: **Free**
3. Click **Create Database**
4. Wait for it to finish creating (~2 minutes)

### Step 2: Copy Database URL
1. Go to your new database dashboard
2. Scroll to **"Connections"**
3. Copy the **"Internal Database URL"** (starts with `postgresql://`)
   - Example: `postgresql://user:pass@dpg-xxxxx-a.oregon-postgres.render.com/dbname`

### Step 3: Update Web Service Environment
1. Go to your web service dashboard
2. Click **"Environment"** in the left sidebar
3. Find `DATABASE_URL` variable:
   - If it exists: Click edit, paste the new URL, save
   - If it doesn't exist: Click **"Add Environment Variable"**
     - Key: `DATABASE_URL`
     - Value: Paste the Internal Database URL
4. Click **"Save Changes"**

### Step 4: Manual Deploy
1. In your web service dashboard
2. Click **"Manual Deploy"** → **"Deploy latest commit"**
3. Monitor the logs

---

## After Successful Deployment

### Verify It Works:
1. Visit your site URL (e.g., `https://your-app.onrender.com`)
2. Check `/admin/` - you should see the Django admin login
3. Default admin credentials (created by build.sh):
   - Username: `admin`
   - Password: `admin123`

### Set Environment Variables (if using Blueprint):
The Blueprint auto-generates SECRET_KEY, but you may want to add:
- `CLOUDINARY_URL` - for media file storage (optional)
- `EMAIL_HOST_USER` - for email functionality (optional)

---

## Common Issues

### "ModuleNotFoundError: cloudinary_storage"
- Already fixed in requirements.txt ✓
- This won't happen with fresh deploy

### "could not translate host name"
- Old DATABASE_URL in environment variables
- Follow steps above to fix

### Build succeeds but site shows error
- Check service logs (not build logs)
- Database might not be linked properly
- Try accessing /admin/ to test

---

## Need Help?
Check logs in Render Dashboard:
- **Build Logs**: Shows installation & migrations
- **Service Logs**: Shows runtime errors
- **Database Logs**: Shows PostgreSQL issues
