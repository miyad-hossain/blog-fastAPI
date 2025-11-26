# Quick Start Guide

Get your Blog API up and running in 5 minutes!

## Prerequisites Check

Before starting, ensure you have:

- [ ] Python 3.10+ installed
- [ ] PostgreSQL 14+ installed and running
- [ ] pip installed

## Quick Setup (5 Steps)

### 1. Install Dependencies (1 min)

```bash
# Create and activate virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### 2. Create Database (1 min)

```sql
-- Open PostgreSQL and run:
CREATE DATABASE blog_db;
```

### 3. Configure Environment (1 min)

```bash
# Copy example file
copy .env.example .env

# Edit .env and update:
# - DATABASE_URL (your PostgreSQL credentials)
# - SECRET_KEY (generate with: openssl rand -hex 32)
# - Admin credentials
```

**Minimum required changes in .env**:

```env
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/blog_db
SECRET_KEY=your-generated-secret-key-here
```

### 4. Initialize Database (1 min)

```bash
# Create tables
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head

# Create admin user
python scripts/init_db.py
```

### 5. Run Application (1 min)

```bash
uvicorn app.main:app --reload
```

## ✅ Verify Installation

Open your browser and visit:

- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

You should see the Swagger UI documentation!

## 🎯 First API Call

### Test Login (Using Swagger UI)

1. Go to http://localhost:8000/docs
2. Find `POST /api/v1/auth/login`
3. Click "Try it out"
4. Enter credentials:
   ```json
   {
     "username": "admin",
     "password": "Admin@123"
   }
   ```
5. Click "Execute"
6. Copy the `access_token` from the response

### Create Your First Blog Post

1. Click the "Authorize" button at the top
2. Paste your access token
3. Find `POST /api/v1/posts`
4. Click "Try it out"
5. Enter:
   ```json
   {
     "title": "Hello World!",
     "content": "This is my first blog post using the API!",
     "is_published": true
   }
   ```
6. Click "Execute"

### View Your Post

1. Find `GET /api/v1/posts`
2. Click "Try it out"
3. Click "Execute"
4. See your post in the response!

## 🚀 What's Next?

Now that your API is running:

1. **Create a normal user**: Use `POST /api/v1/auth/signup`
2. **Add comments**: Login as normal user and comment on posts
3. **Like posts**: Try the like/dislike endpoints
4. **Search**: Test the search functionality
5. **Explore**: Check out all endpoints in the Swagger UI

## 📚 Documentation

- **Full Setup Guide**: See [SETUP.md](file:///d:/Python/blog-api-fast-api/SETUP.md)
- **Implementation Details**: See [walkthrough.md](file:///C:/Users/Miyad/.gemini/antigravity/brain/62de4cee-e39f-48ef-8eca-d577189c3e24/walkthrough.md)
- **API Reference**: http://localhost:8000/docs

## ⚠️ Troubleshooting

**Database connection error?**

- Check PostgreSQL is running
- Verify DATABASE_URL in .env
- Ensure database exists

**Import errors?**

- Activate virtual environment
- Reinstall: `pip install -r requirements.txt`

**Migration errors?**

- Drop database and recreate
- Delete alembic/versions/\*.py (keep **init**.py)
- Run migrations again

## 🎉 Success!

Your Blog API is now running! Start building amazing features! 🚀

For detailed information, see the full documentation in SETUP.md and README.md.
