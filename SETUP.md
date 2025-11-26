# Blog API - Setup Guide

This guide will help you set up and run the Blog API application.

## Prerequisites

- Python 3.10 or higher
- PostgreSQL 14 or higher
- pip (Python package manager)
- Git (optional)

## Step 1: Clone or Navigate to Project

```bash
cd d:/Python/blog-api-fast-api
```

## Step 2: Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/Mac

```bash
python -m venv venv
source venv/bin/activate
```

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Set Up PostgreSQL Database

### Create Database

Open PostgreSQL command line or pgAdmin and run:

```sql
CREATE DATABASE blog_db;
CREATE USER blog_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE blog_db TO blog_user;
```

## Step 5: Configure Environment Variables

1. Copy the example environment file:

   ```bash
   copy .env.example .env
   ```

2. Edit `.env` file with your configuration:

   ```env
   # Database Configuration
   DATABASE_URL=postgresql://blog_user:your_password@localhost:5432/blog_db

   # JWT Settings - CHANGE THESE IN PRODUCTION!
   SECRET_KEY=your-super-secret-key-change-this-in-production

   # Admin User
   ADMIN_EMAIL=admin@example.com
   ADMIN_USERNAME=admin
   ADMIN_PASSWORD=Admin@123
   ```

   **IMPORTANT**:

   - Change `SECRET_KEY` to a random string (you can generate one using `openssl rand -hex 32`)
   - Change admin credentials
   - Update `DATABASE_URL` with your PostgreSQL credentials

## Step 6: Run Database Migrations

```bash
# Initialize Alembic (if not already initialized)
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
alembic upgrade head
```

## Step 7: Initialize Admin User

```bash
python scripts/init_db.py
```

This will create an admin user with credentials from your `.env` file.

## Step 8: Run the Application

### Development Mode

```bash
uvicorn app.main:app --reload
```

### Production Mode

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Step 9: Access the API

- **API Base URL**: http://localhost:8000
- **Swagger Documentation**: http://localhost:8000/docs
- **ReDoc Documentation**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## Testing the API

### 1. Login as Admin

**Endpoint**: `POST /api/v1/auth/login`

**Request**:

```json
{
  "username": "admin",
  "password": "Admin@123"
}
```

**Response**:

```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer"
}
```

Copy the `access_token` for subsequent requests.

### 2. Create a Blog Post (Admin Only)

**Endpoint**: `POST /api/v1/posts`

**Headers**:

```
Authorization: Bearer <your_access_token>
```

**Request**:

```json
{
  "title": "My First Blog Post",
  "content": "This is the content of my first blog post.",
  "is_published": true
}
```

### 3. Get All Blog Posts (Public)

**Endpoint**: `GET /api/v1/posts?page=1&page_size=10`

No authentication required.

### 4. Register a Normal User

**Endpoint**: `POST /api/v1/auth/signup`

**Request**:

```json
{
  "email": "user@example.com",
  "username": "normaluser",
  "password": "User@123",
  "full_name": "Normal User"
}
```

### 5. Comment on a Post (Authenticated)

**Endpoint**: `POST /api/v1/posts/{post_id}/comments`

**Headers**:

```
Authorization: Bearer <user_access_token>
```

**Request**:

```json
{
  "content": "Great post! Thanks for sharing."
}
```

### 6. Like a Post (Authenticated)

**Endpoint**: `POST /api/v1/posts/{post_id}/like`

**Headers**:

```
Authorization: Bearer <user_access_token>
```

### 7. Search Posts (Public)

**Endpoint**: `GET /api/v1/posts/search?q=first&page=1&page_size=10`

No authentication required.

## API Endpoints Summary

### Authentication

- `POST /api/v1/auth/signup` - Register new user
- `POST /api/v1/auth/login` - Login
- `POST /api/v1/auth/logout` - Logout
- `POST /api/v1/auth/refresh` - Refresh token

### Users

- `GET /api/v1/users/me` - Get profile (authenticated)
- `PUT /api/v1/users/me` - Update profile (authenticated)
- `PUT /api/v1/users/me/password` - Change password (authenticated)

### Blog Posts

- `POST /api/v1/posts` - Create post (admin only)
- `GET /api/v1/posts` - Get all posts (public)
- `GET /api/v1/posts/{id}` - Get single post (public)
- `GET /api/v1/posts/search` - Search posts (public)
- `PUT /api/v1/posts/{id}` - Update post (admin only)
- `DELETE /api/v1/posts/{id}` - Delete post (admin only)

### Comments

- `POST /api/v1/posts/{post_id}/comments` - Create comment (authenticated)
- `GET /api/v1/posts/{post_id}/comments` - Get comments (public)
- `PUT /api/v1/comments/{id}` - Update comment (owner)
- `DELETE /api/v1/comments/{id}` - Delete comment (owner/admin)

### Likes

- `POST /api/v1/posts/{post_id}/like` - Like post (authenticated)
- `POST /api/v1/posts/{post_id}/dislike` - Dislike post (authenticated)
- `DELETE /api/v1/posts/{post_id}/reaction` - Remove reaction (authenticated)
- `GET /api/v1/posts/{post_id}/stats` - Get stats (public)

## Troubleshooting

### Database Connection Error

If you get a database connection error:

1. Verify PostgreSQL is running
2. Check DATABASE_URL in `.env`
3. Ensure database exists and user has permissions

### Import Errors

If you get import errors:

1. Ensure virtual environment is activated
2. Reinstall dependencies: `pip install -r requirements.txt`

### Migration Errors

If migrations fail:

1. Drop and recreate the database
2. Delete `alembic/versions/*.py` files (except `__init__.py`)
3. Run `alembic revision --autogenerate -m "Initial migration"` again
4. Run `alembic upgrade head`

## Development Tips

### Creating New Migrations

After modifying models:

```bash
alembic revision --autogenerate -m "Description of changes"
alembic upgrade head
```

### Viewing Database

Use pgAdmin or psql to view database:

```bash
psql -U blog_user -d blog_db
```

### Code Formatting

```bash
black app/
```

### Linting

```bash
flake8 app/
```

## Security Considerations

1. **Change SECRET_KEY**: Use a strong, random secret key in production
2. **Change Admin Password**: Change the default admin password immediately
3. **Use HTTPS**: Always use HTTPS in production
4. **Environment Variables**: Never commit `.env` file to version control
5. **Database Credentials**: Use strong passwords for database users
6. **CORS**: Configure ALLOWED_ORIGINS properly for your frontend

## Next Steps

1. Set up a frontend application
2. Deploy to a cloud platform (AWS, Azure, Heroku, etc.)
3. Set up CI/CD pipeline
4. Add more features (tags, categories, image uploads, etc.)
5. Implement rate limiting
6. Add comprehensive tests

## Support

For issues or questions:

1. Check the API documentation at `/docs`
2. Review the code comments
3. Check the logs in `logs/app.log`

Happy coding! 🚀
