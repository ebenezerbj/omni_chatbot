#!/usr/bin/env python3
"""
Test script to debug database operations
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

# Import from the main app.py file
import app as main_app
from app.models import db
import pymysql

def test_database():
    """Test database connection and operations"""
    print("Testing database operations...")
    
    # Test PyMySQL connection
    try:
        conn = pymysql.connect(
            host='localhost',
            user='root',
            password='',
            database='omni_chatbot'
        )
        print("✅ PyMySQL connection successful")
        conn.close()
    except Exception as e:
        print(f"❌ PyMySQL connection failed: {e}")
        return False
    
    # Test Flask app and SQLAlchemy
    try:
        app = main_app.create_app()
        with app.app_context():
            # Test database service
            guest_user = app.db_service.create_guest_user('test_session_123')
            if guest_user:
                print("✅ Guest user creation successful")
                print(f"   User ID: {guest_user['id']}")
            else:
                print("❌ Guest user creation failed")
                return False
                
    except Exception as e:
        print(f"❌ Flask app test failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    print("✅ All database tests passed!")
    return True

if __name__ == '__main__':
    test_database()
