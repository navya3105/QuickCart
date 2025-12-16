# E-commerce Website Deployment Guide

## 🚀 Production Deployment Options

### Option 1: Heroku (Recommended)
1. Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli
2. Login: `heroku login`
3. Create app: `heroku create your-ecommerce-app`
4. Add PostgreSQL: `heroku addons:create heroku-postgresql:hobby-dev`
5. Set environment variables (see below)
6. Deploy: `git push heroku main`
7. Run migrations: `heroku run python manage.py migrate`
8. Load data: `heroku run python manage.py loaddata initial_data.json`
9. Create superuser: `heroku run python manage.py createsuperuser`
10. Collect static: `heroku run python manage.py collectstatic --noinput`

### Option 2: Railway
1. Sign up at https://railway.app
2. Connect GitHub repository
3. Add PostgreSQL database
4. Set environment variables
5. Auto-deploy from GitHub

## 🔧 Environment Variables Required

Set these in your deployment platform:

```bash
DEBUG=False
SECRET_KEY=your-super-secret-key-generate-new-one
DATABASE_URL=postgresql://user:password@host:port/database
ALLOWED_HOSTS=your-domain.com,your-app.herokuapp.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-gmail-app-password
```

## 📊 Your Database Content
- **Users**: 2 (including admin users)
- **Products**: 1 (with variants and images)  
- **Categories**: 7 (Electronics, Fashion, etc.)

## 🔄 Post-Deployment Commands

After deployment, run these commands:
```bash
# Apply database migrations
python manage.py migrate

# Load your existing data
python manage.py loaddata initial_data.json

# Collect static files
python manage.py collectstatic --noinput

# Create a new superuser (optional)
python manage.py createsuperuser
```

## 📁 Files Ready for Deployment
✅ Procfile (for Heroku)
✅ requirements.txt (all dependencies)
✅ initial_data.json (your existing data)
✅ Production-ready settings
✅ PostgreSQL configuration
✅ Static files configuration
✅ Email configuration

## 🌐 Development Setup (Local)

### 4. Environment Variables
```bash
# Copy the example file
cp .env.example .env

# Edit .env with your values
nano .env
```

### 5. Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### 6. Run Development Server
```bash
python manage.py runserver
```

## 🚀 Production Setup

### Environment Variables (.env file)
```env
SECRET_KEY=your-super-secret-production-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:password@localhost:5432/ecommerce_db
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### Security Checklist
- ✅ SECRET_KEY moved to environment variable
- ✅ DEBUG=False in production
- ✅ ALLOWED_HOSTS configured
- ✅ .env file in .gitignore
- ⚠️ TODO: Configure PostgreSQL
- ⚠️ TODO: Configure email backend
- ⚠️ TODO: Configure HTTPS
- ⚠️ TODO: Configure static files (AWS S3/CDN)

## 📝 Notes

- Never commit the `.env` file to version control
- Use strong, unique SECRET_KEY for production
- Consider using environment-specific settings files
- Set up proper backup strategy for production database