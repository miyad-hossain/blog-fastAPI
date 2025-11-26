# Blog API - FastAPI

A production-ready RESTful API for a blog platform built with FastAPI, featuring user authentication, role-based access control (RBAC), and comprehensive blog management capabilities.

## Features

- 🔐 **User Authentication**: JWT-based authentication with signup, login, and logout
- 👥 **Role-Based Access Control (RBAC)**: Admin and normal user roles with different permissions
- 📝 **Blog Post Management**: Full CRUD operations for blog posts (admin only)
- 💬 **Comment System**: Authenticated users can comment on blog posts
- 👍 **Like/Dislike System**: Users can like or dislike blog posts
- 🔍 **Search Functionality**: Search blog posts by title, content, or author
- 👤 **User Profiles**: Manage user profile information
- 📊 **PostgreSQL Database**: Robust relational database with SQLAlchemy ORM
- 🏗️ **Clean Architecture**: Repository pattern, service layer, and dependency injection
- 📚 **API Documentation**: Auto-generated Swagger/OpenAPI documentation

## Tech Stack

- **Framework**: FastAPI 0.109.0
- **Database**: PostgreSQL with SQLAlchemy 2.0
- **Authentication**: JWT (JSON Web Tokens)
- **Password Hashing**: Bcrypt
- **Migrations**: Alembic
- **Validation**: Pydantic v2
- **Server**: Uvicorn

## Project Structure

```
blog-api-fast-api/
├── app/
│   ├── api/v1/          # API routes
│   ├── core/            # Security, exceptions, middleware
│   ├── models/          # SQLAlchemy models
│   ├── repositories/    # Data access layer
│   ├── schemas/         # Pydantic schemas
│   ├── services/        # Business logic layer
│   ├── utils/           # Helper utilities
│   ├── config.py        # Configuration
│   ├── database.py      # Database setup
│   ├── dependencies.py  # Dependency injection
│   └── main.py          # Application entry point
├── alembic/             # Database migrations
├── tests/               # Test suite
├── .env.example         # Environment variables template
├── requirements.txt     # Python dependencies
└── README.md
```

## Installation

### Prerequisites

- Python 3.10+
- PostgreSQL 14+
- pip

### Setup

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd blog-api-fast-api
   ```

2. **Create and activate virtual environment**

   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**

   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Create PostgreSQL database**

   ```sql
   CREATE DATABASE blog_db;
   ```

6. **Run database migrations**

   ```bash
   alembic upgrade head
   ```

7. **Start the development server**
   ```bash
   uvicorn app.main:app --reload
   ```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, access the interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Authentication

- `POST /api/v1/auth/signup` - Register a new user
- `POST /api/v1/auth/login` - Login and get access token
- `POST /api/v1/auth/logout` - Logout (blacklist token)
- `POST /api/v1/auth/refresh` - Refresh access token

### Users

- `GET /api/v1/users/me` - Get current user profile
- `PUT /api/v1/users/me` - Update current user profile
- `PUT /api/v1/users/me/password` - Change password

### Blog Posts

- `GET /api/v1/posts` - Get all blog posts (public)
- `GET /api/v1/posts/{id}` - Get single blog post (public)
- `GET /api/v1/posts/search` - Search blog posts (public)
- `POST /api/v1/posts` - Create blog post (admin only)
- `PUT /api/v1/posts/{id}` - Update blog post (admin only)
- `DELETE /api/v1/posts/{id}` - Delete blog post (admin only)

### Comments

- `GET /api/v1/posts/{post_id}/comments` - Get comments for a post (public)
- `POST /api/v1/posts/{post_id}/comments` - Create comment (authenticated)
- `PUT /api/v1/comments/{id}` - Update comment (owner only)
- `DELETE /api/v1/comments/{id}` - Delete comment (owner/admin)

### Likes

- `POST /api/v1/posts/{post_id}/like` - Like a post (authenticated)
- `POST /api/v1/posts/{post_id}/dislike` - Dislike a post (authenticated)
- `DELETE /api/v1/posts/{post_id}/reaction` - Remove like/dislike (authenticated)
- `GET /api/v1/posts/{post_id}/stats` - Get like/dislike stats (public)

## User Roles & Permissions

### Admin

- Full CRUD access to blog posts
- Can delete any comment
- All normal user permissions

### Normal User

- Read all blog posts (no authentication required)
- Create, update, delete own comments (authentication required)
- Like/dislike blog posts (authentication required)
- Manage own profile

## Environment Variables

See `.env.example` for all available configuration options.

Key variables:

- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: JWT secret key (change in production!)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time
- `ALLOWED_ORIGINS`: CORS allowed origins

## Development

### Running Tests

```bash
pytest
```

### Code Formatting

```bash
black app/
```

### Linting

```bash
flake8 app/
```

### Creating a New Migration

```bash
alembic revision --autogenerate -m "description"
alembic upgrade head
```

## Security Considerations

- Change `SECRET_KEY` in production
- Use strong passwords for admin accounts
- Enable HTTPS in production
- Configure CORS properly for your frontend domain
- Regularly update dependencies
- Use environment variables for sensitive data

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
