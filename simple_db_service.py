"""
Simplified Database Service for debugging
Uses raw SQL queries to eliminate SQLAlchemy issues
"""

import pymysql
import uuid
from datetime import datetime
from flask import current_app
import logging

logger = logging.getLogger(__name__)

class SimpleDatabaseService:
    """Simplified database service using raw SQL"""
    
    def __init__(self):
        self.connection = None
    
    def get_connection(self):
        """Get database connection"""
        try:
            if not self.connection or not self.connection.open:
                self.connection = pymysql.connect(
                    host=current_app.config.get('MYSQL_HOST', 'localhost'),
                    user=current_app.config.get('MYSQL_USER', 'root'),
                    password=current_app.config.get('MYSQL_PASSWORD', ''),
                    database=current_app.config.get('MYSQL_DATABASE', 'omni_chatbot'),
                    port=current_app.config.get('MYSQL_PORT', 3306),
                    charset='utf8mb4',
                    autocommit=True
                )
            return self.connection
        except Exception as e:
            logger.error(f"Failed to get database connection: {e}")
            return None
    
    def create_guest_user(self, session_id):
        """Create a guest user with raw SQL"""
        try:
            conn = self.get_connection()
            if not conn:
                return None
                
            user_id = str(uuid.uuid4())
            username = f"guest_{session_id[:8]}"
            email = f"guest_{session_id}@temp.local"
            
            with conn.cursor() as cursor:
                sql = """INSERT INTO users 
                        (id, username, email, full_name, user_type, is_active, created_at, updated_at) 
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
                
                now = datetime.now()
                cursor.execute(sql, (
                    user_id, username, email, "Guest User", "guest", 
                    True, now, now
                ))
                
            return {
                'id': user_id,
                'username': username,
                'email': email,
                'full_name': 'Guest User',
                'user_type': 'guest'
            }
            
        except Exception as e:
            logger.error(f"Error creating guest user: {e}")
            return None
    
    def create_conversation(self, user_id, session_id):
        """Create a new conversation with raw SQL"""
        try:
            conn = self.get_connection()
            if not conn:
                return None
                
            conversation_id = str(uuid.uuid4())
            
            with conn.cursor() as cursor:
                sql = """INSERT INTO conversations 
                        (id, user_id, session_id, status, priority, started_at, last_activity) 
                        VALUES (%s, %s, %s, %s, %s, %s, %s)"""
                
                now = datetime.now()
                cursor.execute(sql, (
                    conversation_id, user_id, session_id, "active", "medium", now, now
                ))
                
            return {
                'id': conversation_id,
                'user_id': user_id,
                'session_id': session_id,
                'status': 'active'
            }
            
        except Exception as e:
            logger.error(f"Error creating conversation: {e}")
            return None
    
    # Stub methods to prevent errors in ChatbotService
    def save_message(self, message_data):
        """Stub method - saves message to database"""
        logger.info(f"Save message (stub): {message_data.get('content', 'N/A')}")
        return {'id': str(uuid.uuid4()), 'success': True}
    
    def update_conversation_status(self, conversation_id, status, satisfaction_score=None):
        """Stub method - updates conversation status"""
        logger.info(f"Update conversation status (stub): {conversation_id} -> {status}")
        return True
    
    def create_support_ticket(self, ticket_data):
        """Stub method - creates support ticket"""
        logger.info(f"Create support ticket (stub): {ticket_data.get('subject', 'N/A')}")
        return {'id': str(uuid.uuid4()), 'success': True}
    
    def search_knowledge_base(self, query, limit=3):
        """Stub method - searches knowledge base"""
        logger.info(f"Search knowledge base (stub): {query}")
        return []
    
    def update_daily_analytics(self):
        """Stub method - updates analytics"""
        logger.info("Update daily analytics (stub)")
        return True
    
    def get_conversation_messages(self, conversation_id, limit=50):
        """Stub method - gets conversation messages"""
        logger.info(f"Get conversation messages (stub): {conversation_id}")
        return []
