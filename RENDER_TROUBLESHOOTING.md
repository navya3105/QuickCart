# Render Deployment Troubleshooting

## Quick Fix for Database Connection Error

If you see `could not translate host name` error during deployment:

1. **Delete the old render.yaml deployment** (if exists) from Render dashboard
2. **Use the updated render.yaml** which properly links the database
3. **Redeploy from the Render dashboard**

The updated render.yaml now includes:
- Proper database linking with `fromDatabase` configuration
- Automatic DATABASE_URL environment variable
- PostgreSQL database with proper naming

## Manual Setup Alternative

If using Render dashboard instead of render.yaml:

1. **Create PostgreSQL Database**:
   - Go to Render Dashboard → New → PostgreSQL
   - Name: `ecommerce-postgres`
   - Database Name: `ecommerce_db`
   - User: `ecommerce_user`
   - Plan: Free

2. **Create Web Service**:
   - Go to Render Dashboard → New → Web Service
   - Connect your GitHub repository
   - Build Command: `./build.sh`
   - Start Command: `gunicorn ecommerce.wsgi:application --bind 0.0.0.0:$PORT`

3. **Link Database to Web Service**:
   - In your Web Service settings → Environment
   - Add environment variable:
     - Key: `DATABASE_URL`
     - Value: Copy from your PostgreSQL database's "Internal Database URL"

## Environment Variables to Set in Render Dashboard

Go to your Render service dashboard and set these environment variables:

### Required Variables:
- `SECRET_KEY` = `c-2@v!2^f@_x+##fe0ws#ut6!wl2nxwp1u%^ic6x+b$1bjc$bd`
- `DEBUG` = `False`
- `ALLOWED_HOSTS` = `ecommerce-website.onrender.com`

### Optional Variables:
- `DATABASE_URL` - (automatically set by Render if you add PostgreSQL)

## Testing the Deployment

1. **Health Check**: Visit `https://ecommerce-website.onrender.com/health/` to see if basic Django is working
2. **Admin Panel**: Try `https://ecommerce-website.onrender.com/admin/`
3. **Home Page**: Visit `https://ecommerce-website.onrender.com/`

## Common Issues:

### Bad Request (400)
- **ALLOWED_HOSTS**: Make sure your domain is in ALLOWED_HOSTS
- **Environment Variables**: Verify all required env vars are set in Render
- **CSRF**: Check if CSRF_TRUSTED_ORIGINS includes your domain

### Internal Server Error (500)
- **Database**: Check if DATABASE_URL is properly set
- **Static Files**: Ensure collectstatic runs successfully in build
- **Missing Dependencies**: Check if all packages in requirements.txt are installed

### Logs
Check Render deployment logs for detailed error messages:
- Build logs: Shows pip install and collectstatic output
- Deploy logs: Shows application startup
- Service logs: Shows runtime errors

## Files Modified for Render:
- `settings.py` - Production settings, ALLOWED_HOSTS, security settings
- `build.sh` - Build script for Render
- `render.yaml` - Render service configuration
- `Procfile` - Gunicorn command
- `requirements.txt` - Python dependencies

## Deployment Notes:
- Ensure all packages in requirements.txt are properly installed
- Cloudinary packages (cloudinary, django-cloudinary-storage) are required
- Build script creates media directories automatically