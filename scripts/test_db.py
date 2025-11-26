"""
Database Connection Test Script

This script tests if your PostgreSQL database is accessible.
Run this before running migrations.
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).resolve().parents[1]))

try:
    from app.config import settings
    from sqlalchemy import create_engine, text
    
    print("=" * 60)
    print("Testing Database Connection")
    print("=" * 60)
    
    # Try to create engine
    print(f"\n1. Creating database engine...")
    print(f"   Database URL: {settings.DATABASE_URL.split('@')[1] if '@' in settings.DATABASE_URL else 'Invalid URL'}")
    
    engine = create_engine(settings.DATABASE_URL)
    
    # Try to connect
    print(f"\n2. Testing connection...")
    with engine.connect() as conn:
        result = conn.execute(text("SELECT version()"))
        version = result.fetchone()[0]
        print(f"   ✅ Connection successful!")
        print(f"   PostgreSQL version: {version.split(',')[0]}")
    
    # Check if tables exist
    print(f"\n3. Checking for existing tables...")
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public'
        """))
        tables = result.fetchall()
        
        if tables:
            print(f"   Found {len(tables)} existing tables:")
            for table in tables:
                print(f"   - {table[0]}")
        else:
            print(f"   No tables found (this is normal for a new database)")
    
    print("\n" + "=" * 60)
    print("✅ Database connection test PASSED!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Run migrations: alembic revision --autogenerate -m 'Initial migration'")
    print("2. Apply migrations: alembic upgrade head")
    print("3. Initialize admin user: python scripts/init_db.py")
    
except Exception as e:
    print("\n" + "=" * 60)
    print("❌ Database connection test FAILED!")
    print("=" * 60)
    print(f"\nError: {str(e)}")
    print("\nTroubleshooting:")
    print("1. Check if PostgreSQL is running")
    print("2. Verify DATABASE_URL in .env file")
    print("3. Ensure database exists: CREATE DATABASE blog_db;")
    print("4. Check database user has permissions")
    sys.exit(1)
