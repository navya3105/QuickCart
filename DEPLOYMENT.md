# Environment Setup Guide

## 🔧 Development Setup

### 1. Clone and Setup
```bash
git clone <your-repo>
cd ecommerce
```

### 2. Create Virtual Environment (Recommended)
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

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