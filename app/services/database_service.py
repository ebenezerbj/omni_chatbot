"""
Database service for managing database operations
Handles the modern communication gap challenges through data management
"""

import pymysql
from pymysql import Error
from datetime import datetime, date
from flask import current_app
from app.models import db, User, Conversation, Message, SupportTicket, KnowledgeBase, Feedback, Analytics
import uuid

class DatabaseService:
    """Service for database operations and communication gap analysis"""
    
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
        except Error as e:
            current_app.logger.error(f"Failed to get database connection: {e}")
            return None
    
"""
Database service for managing database operations
Handles the modern communication gap challenges through data management
"""

import pymysql
from pymysql import Error
import json
from datetime import datetime, date
from flask import current_app
from app.models import db, User, Conversation, Message, SupportTicket, KnowledgeBase, Feedback, Analytics
import uuid

class DatabaseService:
    """Service for database operations and communication gap analysis"""
    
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
        except Error as e:
            current_app.logger.error(f"Failed to get database connection: {e}")
            return None
    
    # Customer Management
    def create_customer(self, customer_data):
        """Create a new customer record"""
        try:
            connection = self.get_connection()
            cursor = connection.cursor(pymysql.cursors.DictCursor)
            
            customer_id = str(uuid.uuid4())
            
            insert_query = """
            INSERT INTO customers (
                id, customer_type, title, first_name, middle_name, surname, 
                company_name, gender, id_type, id_number, company_number, 
                date_of_birth, home_address, postal_address, country, 
                email, mobile_phone, account_type, account_ownership, 
                account_number, product_name, account_status, account_branch, 
                account_currency, account_balance, created_by
            ) VALUES (
                %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 
                %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
            )
            """
            
            cursor.execute(insert_query, (
                customer_id,
                customer_data['customer_type'],
                customer_data.get('title'),
                customer_data.get('first_name'),
                customer_data.get('middle_name'),
                customer_data.get('surname'),
                customer_data.get('company_name'),
                customer_data.get('gender'),
                customer_data['id_type'],
                customer_data['id_number'],
                customer_data.get('company_number'),
                customer_data.get('date_of_birth'),
                customer_data.get('home_address'),
                customer_data.get('postal_address'),
                customer_data['country'],
                customer_data['email'],
                customer_data['mobile_phone'],
                customer_data['account_type'],
                customer_data['account_ownership'],
                customer_data['account_number'],
                customer_data['product_name'],
                customer_data.get('account_status', 'active'),
                customer_data['account_branch'],
                customer_data.get('account_currency', 'GHS'),
                customer_data.get('account_balance', 0.00),
                customer_data.get('created_by')
            ))
            
            cursor.close()
            current_app.logger.info(f"Customer created successfully: {customer_id}")
            return customer_id
            
        except Error as e:
            current_app.logger.error(f"Failed to create customer: {e}")
            if cursor:
                cursor.close()
            return None
    
    def get_customer_by_id(self, customer_id):
        """Get customer by ID"""
        try:
            connection = self.get_connection()
            cursor = connection.cursor(pymysql.cursors.DictCursor)
            
            cursor.execute("SELECT * FROM customers WHERE id = %s", (customer_id,))
            customer = cursor.fetchone()
            cursor.close()
            
            return customer
            
        except Error as e:
            current_app.logger.error(f"Failed to get customer: {e}")
            if cursor:
                cursor.close()
            return None
    
    def get_customer_by_account_number(self, account_number):
        """Get customer by account number"""
        try:
            connection = self.get_connection()
            cursor = connection.cursor(pymysql.cursors.DictCursor)
            
            cursor.execute("SELECT * FROM customers WHERE account_number = %s", (account_number,))
            customer = cursor.fetchone()
            cursor.close()
            
            return customer
            
        except Error as e:
            current_app.logger.error(f"Failed to get customer by account number: {e}")
            if cursor:
                cursor.close()
            return None
    
    def get_customer_by_email(self, email):
        """Get customer by email"""
        try:
            connection = self.get_connection()
            cursor = connection.cursor(pymysql.cursors.DictCursor)
            
            cursor.execute("SELECT * FROM customers WHERE email = %s", (email,))
            customer = cursor.fetchone()
            cursor.close()
            
            return customer
            
        except Error as e:
            current_app.logger.error(f"Failed to get customer by email: {e}")
            if cursor:
                cursor.close()
            return None
    
    def update_customer(self, customer_id, update_data):
        """Update customer information"""
        try:
            connection = self.get_connection()
            cursor = connection.cursor(pymysql.cursors.DictCursor)
            
            # Build dynamic update query
            set_clauses = []
            values = []
            
            for field, value in update_data.items():
                if field != 'id':  # Don't allow ID updates
                    set_clauses.append(f"{field} = %s")
                    values.append(value)
            
            if not set_clauses:
                return False
            
            # Add updated_at and customer_id
            set_clauses.append("updated_at = CURRENT_TIMESTAMP")
            values.append(customer_id)
            
            update_query = f"UPDATE customers SET {', '.join(set_clauses)} WHERE id = %s"
            
            cursor.execute(update_query, values)
            cursor.close()
            
            current_app.logger.info(f"Customer updated successfully: {customer_id}")
            return True
            
        except Error as e:
            current_app.logger.error(f"Failed to update customer: {e}")
            if cursor:
                cursor.close()
            return False
    
    def search_customers(self, search_criteria):
        """Search customers based on various criteria"""
        try:
            connection = self.get_connection()
            cursor = connection.cursor(pymysql.cursors.DictCursor)
            
            where_clauses = []
            values = []
            
            for field, value in search_criteria.items():
                if value is not None and value != '':
                    if field in ['first_name', 'surname', 'company_name', 'email']:
                        where_clauses.append(f"{field} LIKE %s")
                        values.append(f"%{value}%")
                    else:
                        where_clauses.append(f"{field} = %s")
                        values.append(value)
            
            if not where_clauses:
                # Return all customers if no criteria
                query = "SELECT * FROM customers ORDER BY created_at DESC LIMIT 100"
                cursor.execute(query)
            else:
                query = f"SELECT * FROM customers WHERE {' AND '.join(where_clauses)} ORDER BY created_at DESC"
                cursor.execute(query, values)
            
            customers = cursor.fetchall()
            cursor.close()
            
            return customers
            
        except Error as e:
            current_app.logger.error(f"Failed to search customers: {e}")
            if cursor:
                cursor.close()
            return []
    
    def authenticate_customer(self, account_number, pin_or_password):
        """Authenticate customer using account number and PIN/password"""
        try:
            connection = self.get_connection()
            cursor = connection.cursor(pymysql.cursors.DictCursor)
            
            # For demo purposes, we'll use a simple PIN check (last 4 digits of phone number)
            # In production, this would be properly hashed and secured
            query = """
            SELECT 
                id,
                CONCAT(first_name, ' ', surname) as full_name,
                company_name,
                customer_type,
                account_number,
                account_type,
                account_status,
                email,
                mobile_phone,
                RIGHT(mobile_phone, 4) as pin
            FROM customers 
            WHERE account_number = %s AND account_status = 'active'
            """
            
            cursor.execute(query, (account_number,))
            customer = cursor.fetchone()
            cursor.close()
            
            if customer:
                # Simple PIN verification (last 4 digits of phone)
                if customer['pin'] == pin_or_password:
                    # Remove sensitive data before returning
                    del customer['pin']
                    return customer
                else:
                    current_app.logger.warning(f"Invalid PIN for account {account_number}")
            else:
                current_app.logger.warning(f"Account not found or inactive: {account_number}")
                
            return None
            
        except Error as e:
            current_app.logger.error(f"Failed to authenticate customer: {e}")
            return None

    def get_customer_account_summary(self, customer_id):
        """Get customer account summary"""
        try:
            connection = self.get_connection()
            cursor = connection.cursor(pymysql.cursors.DictCursor)
            
            query = """
            SELECT 
                CONCAT(first_name, ' ', surname) as full_name,
                company_name,
                customer_type,
                account_number,
                account_type,
                product_name,
                account_status,
                account_balance,
                account_currency,
                account_branch,
                email,
                mobile_phone
            FROM customers 
            WHERE id = %s
            """
            
            cursor.execute(query, (customer_id,))
            summary = cursor.fetchone()
            cursor.close()
            
            return summary
            
        except Error as e:
            current_app.logger.error(f"Failed to get customer account summary: {e}")
            if cursor:
                cursor.close()
            return None

    def get_customer_account_balance(self, customer_id):
        """Get customer account balance and details"""
        try:
            connection = self.get_connection()
            cursor = connection.cursor(pymysql.cursors.DictCursor)
            
            query = """
            SELECT 
                account_number,
                account_type,
                account_balance,
                account_currency,
                account_status,
                CONCAT(first_name, ' ', surname) as account_holder
            FROM customers 
            WHERE id = %s AND account_status = 'active'
            """
            
            cursor.execute(query, (customer_id,))
            balance_info = cursor.fetchone()
            cursor.close()
            
            return balance_info
            
        except Error as e:
            current_app.logger.error(f"Failed to get customer balance: {e}")
            return None

    # User Management
    def create_user(self, user_data):
        """Create a new user"""
        try:
            user = User(
                id=str(uuid.uuid4()),
                username=user_data['username'],
                email=user_data['email'],
                full_name=user_data['full_name'],
                user_type=user_data.get('user_type', 'customer'),
                preferred_language=user_data.get('preferred_language', 'en'),
                communication_style=user_data.get('communication_style', 'casual')
            )
            
            if 'password' in user_data:
                user.set_password(user_data['password'])
            
            db.session.add(user)
            db.session.commit()
            return user.to_dict()
            
        except Exception as e:
            db.session.rollback()
            current_app.logger.error(f"Error creating user: {e}")
            return None
    
    def get_user_by_email(self, email):
        """Get user by email"""
        try:
            user = User.query.filter_by(email=email).first()
            return user.to_dict() if user else None
        except Exception as e:
            current_app.logger.error(f"Error getting user by email: {e}")
            return None
    
    def create_guest_user(self, session_id):
        """Create a guest user for anonymous chat"""
        try:
            user = User(
                id=str(uuid.uuid4()),
                username=f"guest_{session_id[:8]}",
                email=f"guest_{session_id}@temp.local",
                full_name="Guest User",
                user_type='guest',
                is_active=True
            )
            
            db.session.add(user)
            db.session.commit()
            return user.to_dict()
            
        except Exception as e:
            db.session.rollback()
            current_app.logger.error(f"Error creating guest user: {e}")
            return None
    
    # Conversation Management
    def create_conversation(self, user_id, session_id=None, title=None):
        """Create a new conversation using direct MySQL"""
        try:
            import uuid
            from datetime import datetime
            
            conversation_id = str(uuid.uuid4())
            now = datetime.utcnow()
            
            # Create conversation with direct MySQL query since we don't have a conversations table
            # For now, just return a mock conversation object that the chatbot expects
            conversation_data = {
                'id': conversation_id,
                'user_id': user_id,
                'session_id': session_id,
                'title': title or "New Conversation",
                'status': 'active',
                'started_at': now.isoformat(),
                'last_activity': now.isoformat()
            }
            
            current_app.logger.info(f"Created mock conversation: {conversation_data}")
            return conversation_data
            
        except Exception as e:
            current_app.logger.error(f"Error creating conversation: {e}")
            return None
    
    def get_conversation(self, conversation_id):
        """Get conversation by ID"""
        try:
            conversation = Conversation.query.get(conversation_id)
            return conversation.to_dict() if conversation else None
        except Exception as e:
            current_app.logger.error(f"Error getting conversation: {e}")
            return None
    
    def update_conversation_status(self, conversation_id, status, satisfaction_score=None):
        """Update conversation status and satisfaction"""
        try:
            conversation = Conversation.query.get(conversation_id)
            if conversation:
                conversation.status = status
                conversation.last_activity = datetime.utcnow()
                
                if satisfaction_score:
                    conversation.satisfaction_score = satisfaction_score
                
                if status in ['resolved', 'abandoned']:
                    conversation.ended_at = datetime.utcnow()
                
                db.session.commit()
                return True
            return False
            
        except Exception as e:
            db.session.rollback()
            current_app.logger.error(f"Error updating conversation status: {e}")
            return False
    
    # Message Management
    def save_message(self, message_data):
        """Save a message to the database"""
        try:
            message = Message(
                id=str(uuid.uuid4()),
                conversation_id=message_data['conversation_id'],
                content=message_data['content'],
                message_type=message_data['message_type'],
                intent=message_data.get('intent'),
                entities=message_data.get('entities'),
                sentiment=message_data.get('sentiment'),
                sentiment_score=message_data.get('sentiment_score'),
                confidence_score=message_data.get('confidence_score'),
                language=message_data.get('language', 'en'),
                response_source=message_data.get('response_source'),
                response_time=message_data.get('response_time'),
                created_at=datetime.utcnow()
            )
            
            # Update conversation last activity
            conversation = Conversation.query.get(message_data['conversation_id'])
            if conversation:
                conversation.last_activity = datetime.utcnow()
            
            db.session.add(message)
            db.session.commit()
            return message.to_dict()
            
        except Exception as e:
            db.session.rollback()
            current_app.logger.error(f"Error saving message: {e}")
            return None
    
    def get_conversation_messages(self, conversation_id, limit=50):
        """Get messages for a conversation"""
        try:
            messages = Message.query.filter_by(conversation_id=conversation_id)\
                                  .order_by(Message.created_at.desc())\
                                  .limit(limit).all()
            return [msg.to_dict() for msg in reversed(messages)]
        except Exception as e:
            current_app.logger.error(f"Error getting conversation messages: {e}")
            return []
    
    # Knowledge Base Management
    def search_knowledge_base(self, query, category=None, language='en', limit=5):
        """Search knowledge base for relevant content"""
        try:
            kb_query = KnowledgeBase.query.filter(
                KnowledgeBase.is_active == True,
                KnowledgeBase.language == language
            )
            
            if category:
                kb_query = kb_query.filter(KnowledgeBase.category == category)
            
            # Simple keyword search (can be enhanced with full-text search)
            kb_query = kb_query.filter(
                db.or_(
                    KnowledgeBase.title.contains(query),
                    KnowledgeBase.content.contains(query)
                )
            )
            
            results = kb_query.limit(limit).all()
            
            # Update usage count
            for result in results:
                result.usage_count += 1
                result.last_used = datetime.utcnow()
            
            db.session.commit()
            return [kb.to_dict() for kb in results]
            
        except Exception as e:
            current_app.logger.error(f"Error searching knowledge base: {e}")
            return []
    
    def add_knowledge_base_entry(self, kb_data):
        """Add new knowledge base entry"""
        try:
            kb_entry = KnowledgeBase(
                id=str(uuid.uuid4()),
                title=kb_data['title'],
                content=kb_data['content'],
                category=kb_data['category'],
                keywords=kb_data.get('keywords', []),
                intents=kb_data.get('intents', []),
                language=kb_data.get('language', 'en'),
                created_by=kb_data.get('created_by'),
                is_active=True
            )
            
            db.session.add(kb_entry)
            db.session.commit()
            return kb_entry.to_dict()
            
        except Exception as e:
            db.session.rollback()
            current_app.logger.error(f"Error adding knowledge base entry: {e}")
            return None
    
    # Support Ticket Management
    def create_support_ticket(self, ticket_data):
        """Create a support ticket for escalated issues"""
        try:
            ticket = SupportTicket(
                id=str(uuid.uuid4()),
                ticket_number=self._generate_ticket_number(),
                user_id=ticket_data['user_id'],
                conversation_id=ticket_data.get('conversation_id'),
                subject=ticket_data['subject'],
                description=ticket_data['description'],
                category=ticket_data['category'],
                priority=ticket_data.get('priority', 'medium'),
                escalation_reason=ticket_data.get('escalation_reason'),
                communication_breakdown=ticket_data.get('communication_breakdown'),
                ai_failure_points=ticket_data.get('ai_failure_points')
            )
            
            db.session.add(ticket)
            db.session.commit()
            return ticket.to_dict()
            
        except Exception as e:
            db.session.rollback()
            current_app.logger.error(f"Error creating support ticket: {e}")
            return None
    
    def _generate_ticket_number(self):
        """Generate unique ticket number"""
        import random
        import string
        
        while True:
            number = 'TKT-' + ''.join(random.choices(string.digits, k=6))
            existing = SupportTicket.query.filter_by(ticket_number=number).first()
            if not existing:
                return number
    
    # Feedback Management
    def save_feedback(self, feedback_data):
        """Save user feedback"""
        try:
            feedback = Feedback(
                id=str(uuid.uuid4()),
                user_id=feedback_data['user_id'],
                conversation_id=feedback_data.get('conversation_id'),
                message_id=feedback_data.get('message_id'),
                rating=feedback_data['rating'],
                comment=feedback_data.get('comment'),
                feedback_type=feedback_data.get('feedback_type', 'response'),
                communication_clarity=feedback_data.get('communication_clarity'),
                response_helpfulness=feedback_data.get('response_helpfulness'),
                resolution_satisfaction=feedback_data.get('resolution_satisfaction')
            )
            
            db.session.add(feedback)
            db.session.commit()
            return feedback.to_dict()
            
        except Exception as e:
            db.session.rollback()
            current_app.logger.error(f"Error saving feedback: {e}")
            return None
    
    # Analytics and Communication Gap Analysis
    def update_daily_analytics(self):
        """Update daily analytics data"""
        try:
            today = date.today()
            
            # Get or create analytics record for today
            analytics = Analytics.query.filter_by(date=today).first()
            if not analytics:
                analytics = Analytics(id=str(uuid.uuid4()), date=today)
                db.session.add(analytics)
            
            # Calculate metrics
            analytics.total_conversations = Conversation.query.filter(
                db.func.date(Conversation.started_at) == today
            ).count()
            
            analytics.successful_resolutions = Conversation.query.filter(
                db.func.date(Conversation.started_at) == today,
                Conversation.status == 'resolved'
            ).count()
            
            analytics.escalated_conversations = Conversation.query.filter(
                db.func.date(Conversation.started_at) == today,
                Conversation.status == 'escalated'
            ).count()
            
            # Calculate satisfaction score
            avg_satisfaction = db.session.query(db.func.avg(Conversation.satisfaction_score))\
                                      .filter(db.func.date(Conversation.started_at) == today)\
                                      .scalar()
            analytics.average_satisfaction_score = float(avg_satisfaction) if avg_satisfaction else None
            
            db.session.commit()
            return analytics.to_dict()
            
        except Exception as e:
            db.session.rollback()
            current_app.logger.error(f"Error updating analytics: {e}")
            return None
    
    def get_communication_gap_insights(self, days=7):
        """Get communication gap insights"""
        try:
            # Get conversations with low satisfaction scores
            poor_conversations = db.session.query(Conversation)\
                                          .filter(Conversation.satisfaction_score < 3.0)\
                                          .filter(Conversation.started_at >= datetime.utcnow() - datetime.timedelta(days=days))\
                                          .all()
            
            # Analyze common issues
            common_issues = {}
            escalation_reasons = []
            
            for conv in poor_conversations:
                if conv.communication_gaps:
                    for gap in conv.communication_gaps:
                        issue = gap.get('issue', 'Unknown')
                        common_issues[issue] = common_issues.get(issue, 0) + 1
            
            # Get escalation data
            tickets = SupportTicket.query.filter(
                SupportTicket.created_at >= datetime.utcnow() - datetime.timedelta(days=days)
            ).all()
            
            for ticket in tickets:
                if ticket.escalation_reason:
                    escalation_reasons.append(ticket.escalation_reason)
            
            return {
                'poor_satisfaction_count': len(poor_conversations),
                'common_communication_issues': common_issues,
                'escalation_reasons': escalation_reasons,
                'total_tickets': len(tickets),
                'analysis_period_days': days
            }
            
        except Exception as e:
            current_app.logger.error(f"Error getting communication gap insights: {e}")
            return None
    
    def get_performance_metrics(self, days=7):
        """Get chatbot performance metrics"""
        try:
            start_date = datetime.utcnow() - datetime.timedelta(days=days)
            
            # Basic metrics
            total_conversations = Conversation.query.filter(Conversation.started_at >= start_date).count()
            resolved_conversations = Conversation.query.filter(
                Conversation.started_at >= start_date,
                Conversation.status == 'resolved'
            ).count()
            
            # Resolution rate
            resolution_rate = (resolved_conversations / total_conversations * 100) if total_conversations > 0 else 0
            
            # Average satisfaction
            avg_satisfaction = db.session.query(db.func.avg(Conversation.satisfaction_score))\
                                      .filter(Conversation.started_at >= start_date)\
                                      .scalar()
            
            # Response time analysis
            avg_response_time = db.session.query(db.func.avg(Message.response_time))\
                                        .filter(Message.created_at >= start_date,
                                               Message.message_type == 'bot')\
                                        .scalar()
            
            return {
                'total_conversations': total_conversations,
                'resolved_conversations': resolved_conversations,
                'resolution_rate': round(resolution_rate, 2),
                'average_satisfaction': round(float(avg_satisfaction), 2) if avg_satisfaction else None,
                'average_response_time': round(float(avg_response_time), 2) if avg_response_time else None,
                'analysis_period_days': days
            }
            
        except Exception as e:
            current_app.logger.error(f"Error getting performance metrics: {e}")
            return None

    # Excel Import Methods
    def import_customers_from_dataframe(self, df):
        """Import customers from pandas DataFrame"""
        try:
            import pandas as pd
            
            connection = self.get_connection()
            if not connection:
                raise Exception("Could not connect to database")
            
            cursor = connection.cursor()
            imported = 0
            skipped = 0
            errors = []
            
            for index, row in df.iterrows():
                try:
                    # Skip empty rows or header rows
                    if pd.isna(row.get('customer_type')) or row.get('customer_type') == 'customer_type':
                        skipped += 1
                        continue
                    
                    # Generate UUID for customer
                    customer_id = str(uuid.uuid4())
                    
                    # Prepare customer data
                    customer_data = {
                        'id': customer_id,
                        'customer_type': str(row.get('customer_type', '')).lower().strip(),
                        'title': str(row.get('title', '')).strip() if pd.notna(row.get('title')) else None,
                        'first_name': str(row.get('first_name', '')).strip() if pd.notna(row.get('first_name')) else None,
                        'middle_name': str(row.get('middle_name', '')).strip() if pd.notna(row.get('middle_name')) else None,
                        'surname': str(row.get('surname', '')).strip() if pd.notna(row.get('surname')) else None,
                        'company_name': str(row.get('company_name', '')).strip() if pd.notna(row.get('company_name')) else None,
                        'company_number': str(row.get('company_number', '')).strip() if pd.notna(row.get('company_number')) else None,
                        'gender': str(row.get('gender', '')).lower().strip() if pd.notna(row.get('gender')) else None,
                        'date_of_birth': row.get('date_of_birth') if pd.notna(row.get('date_of_birth')) else None,
                        'id_type': str(row.get('id_type', '')).lower().strip() if pd.notna(row.get('id_type')) else None,
                        'id_number': str(row.get('id_number', '')).strip() if pd.notna(row.get('id_number')) else None,
                        'home_address': str(row.get('home_address', '')).strip() if pd.notna(row.get('home_address')) else None,
                        'postal_address': str(row.get('postal_address', '')).strip() if pd.notna(row.get('postal_address')) else None,
                        'country': str(row.get('country', 'Ghana')).strip(),
                        'email': str(row.get('email', '')).strip() if pd.notna(row.get('email')) else None,
                        'mobile_phone': str(row.get('mobile_phone', '')).strip() if pd.notna(row.get('mobile_phone')) else None,
                        'created_at': datetime.now(),
                        'updated_at': datetime.now()
                    }
                    
                    # Convert date_of_birth if it's a string
                    if isinstance(customer_data['date_of_birth'], str):
                        try:
                            customer_data['date_of_birth'] = datetime.strptime(customer_data['date_of_birth'], '%Y-%m-%d').date()
                        except:
                            customer_data['date_of_birth'] = None
                    elif isinstance(customer_data['date_of_birth'], datetime):
                        customer_data['date_of_birth'] = customer_data['date_of_birth'].date()
                    
                    # Check if customer already exists (by email or ID number)
                    check_sql = """
                        SELECT id FROM customers 
                        WHERE email = %s OR id_number = %s
                    """
                    cursor.execute(check_sql, (customer_data['email'], customer_data['id_number']))
                    existing = cursor.fetchone()
                    
                    if existing:
                        skipped += 1
                        continue
                    
                    # Insert customer
                    insert_sql = """
                        INSERT INTO customers (
                            id, customer_type, title, first_name, middle_name, surname,
                            company_name, company_number, gender, date_of_birth, id_type, id_number,
                            home_address, postal_address, country, email, mobile_phone,
                            created_at, updated_at
                        ) VALUES (
                            %(id)s, %(customer_type)s, %(title)s, %(first_name)s, %(middle_name)s, %(surname)s,
                            %(company_name)s, %(company_number)s, %(gender)s, %(date_of_birth)s, %(id_type)s, %(id_number)s,
                            %(home_address)s, %(postal_address)s, %(country)s, %(email)s, %(mobile_phone)s,
                            %(created_at)s, %(updated_at)s
                        )
                    """
                    
                    cursor.execute(insert_sql, customer_data)
                    imported += 1
                    
                except Exception as e:
                    errors.append(f"Row {index + 1}: {str(e)}")
                    continue
            
            cursor.close()
            return {
                'imported': imported,
                'skipped': skipped,
                'errors': len(errors),
                'error_details': errors[:10]  # Return first 10 errors
            }
            
        except Exception as e:
            current_app.logger.error(f"Customer import error: {e}")
            raise e

    def import_accounts_from_dataframe(self, df):
        """Import accounts from pandas DataFrame"""
        try:
            import pandas as pd
            
            connection = self.get_connection()
            if not connection:
                raise Exception("Could not connect to database")
            
            cursor = connection.cursor()
            
            # Check current account count for debugging
            cursor.execute("SELECT COUNT(*) FROM accounts")
            current_count = cursor.fetchone()[0]
            current_app.logger.info(f"Account import starting: {current_count} accounts currently in database, importing {len(df)} new records")
            
            imported = 0
            skipped = 0
            errors = []
            
            for index, row in df.iterrows():
                try:
                    # Skip empty rows or header rows
                    if pd.isna(row.get('account_number')) or row.get('account_number') == 'account_number':
                        skipped += 1
                        continue
                    
                    # Log the first few rows for debugging
                    if index < 5:
                        current_app.logger.info(f"Processing account row {index}: account_number={row.get('account_number')}, customer_id={row.get('customer_id')}")
                    
                    # Generate UUID for account
                    account_id = str(uuid.uuid4())
                    
                    # Prepare account data
                    account_data = {
                        'id': account_id,
                        'customer_id': str(row.get('customer_id', '')).strip() if pd.notna(row.get('customer_id')) else None,
                        'account_number': str(row.get('account_number', '')).strip(),
                        'account_title': str(row.get('account_title', '')).strip() if pd.notna(row.get('account_title')) else None,
                        'category': str(row.get('category', '')).strip() if pd.notna(row.get('category')) else None,
                        'account_officer': str(row.get('account_officer', '')).strip() if pd.notna(row.get('account_officer')) else None,
                        'alternative_account_id': str(row.get('alternative_account_id', '')).strip() if pd.notna(row.get('alternative_account_id')) else None,
                        'online_balance': float(row.get('online_balance', 0)) if pd.notna(row.get('online_balance')) else 0.0,
                        'inactive_marker': str(row.get('inactive_marker', 'N')).upper().strip()[:1],
                        'co_code': str(row.get('co_code', '')).strip() if pd.notna(row.get('co_code')) else None,
                        'sms_subscribe': str(row.get('sms_subscribe', 'N')).upper().strip()[:1],
                        'product_name': str(row.get('product_name', '')).strip() if pd.notna(row.get('product_name')) else None,
                        'account_branch': str(row.get('account_branch', '')).strip() if pd.notna(row.get('account_branch')) else None,
                        'account_currency': str(row.get('account_currency', 'GHS')).strip(),
                        'created_at': datetime.now(),
                        'updated_at': datetime.now()
                    }
                    
                    # Validate and resolve customer_id if provided
                    if account_data['customer_id']:
                        # First try direct UUID match
                        check_customer_sql = "SELECT id FROM customers WHERE id = %s"
                        cursor.execute(check_customer_sql, (account_data['customer_id'],))
                        customer_match = cursor.fetchone()
                        
                        if not customer_match:
                            # Try to match by other identifiers if UUID doesn't work
                            # Check if it's an account number that should match to a customer's account
                            alt_customer_sql = """
                                SELECT id FROM customers 
                                WHERE id_number = %s 
                                   OR email = %s 
                                   OR (first_name IS NOT NULL AND CONCAT(first_name, ' ', COALESCE(surname, '')) = %s)
                                   OR company_name = %s
                                LIMIT 1
                            """
                            search_term = account_data['customer_id']
                            cursor.execute(alt_customer_sql, (search_term, search_term, search_term, search_term))
                            customer_match = cursor.fetchone()
                            
                            if customer_match:
                                # Update the customer_id to the actual UUID
                                account_data['customer_id'] = customer_match[0]
                                current_app.logger.info(f"Account {account_data['account_number']}: Resolved customer reference '{search_term}' to UUID {customer_match[0][:8]}...")
                            else:
                                # If we still can't find a match, we'll continue without a customer_id link for now
                                # This allows accounts to be imported even without perfect customer matching
                                current_app.logger.warning(f"Account {account_data['account_number']}: Customer reference '{search_term}' not found, importing without customer link")
                                account_data['customer_id'] = None
                    
                    # Check if account already exists
                    check_sql = "SELECT id FROM accounts WHERE account_number = %s"
                    cursor.execute(check_sql, (account_data['account_number'],))
                    existing_account = cursor.fetchone()
                    if existing_account:
                        skipped += 1
                        if index < 10:  # Log first 10 skips for debugging
                            current_app.logger.info(f"Account {account_data['account_number']} already exists, skipping (row {index + 1})")
                        continue
                    
                    # Insert account
                    insert_sql = """
                        INSERT INTO accounts (
                            id, customer_id, account_number, account_title, category,
                            account_officer, alternative_account_id, online_balance,
                            inactive_marker, co_code, sms_subscribe, product_name,
                            account_branch, account_currency, created_at, updated_at
                        ) VALUES (
                            %(id)s, %(customer_id)s, %(account_number)s, %(account_title)s, %(category)s,
                            %(account_officer)s, %(alternative_account_id)s, %(online_balance)s,
                            %(inactive_marker)s, %(co_code)s, %(sms_subscribe)s, %(product_name)s,
                            %(account_branch)s, %(account_currency)s, %(created_at)s, %(updated_at)s
                        )
                    """
                    
                    cursor.execute(insert_sql, account_data)
                    imported += 1
                    
                    # Log successful imports for the first few records
                    if imported <= 10:
                        current_app.logger.info(f"Successfully imported account {account_data['account_number']} (#{imported})")
                    elif imported % 1000 == 0:
                        current_app.logger.info(f"Import progress: {imported} accounts imported...")
                    
                except Exception as e:
                    errors.append(f"Row {index + 1}: {str(e)}")
                    current_app.logger.error(f"Error importing account row {index + 1}: {str(e)}")
                    continue
            
            cursor.close()
            
            # Log final summary
            current_app.logger.info(f"Account import completed: {imported} imported, {skipped} skipped, {len(errors)} errors out of {len(df)} total rows")
            
            return {
                'imported': imported,
                'skipped': skipped,
                'errors': len(errors),
                'error_details': errors[:10]  # Return first 10 errors
            }
            
        except Exception as e:
            current_app.logger.error(f"Account import error: {e}")
            raise e

    def get_statistics(self):
        """Get database statistics"""
        try:
            connection = self.get_connection()
            if not connection:
                return {'customers': 0, 'accounts': 0}
            
            cursor = connection.cursor()
            
            # Get customer count
            cursor.execute("SELECT COUNT(*) FROM customers")
            customer_count = cursor.fetchone()[0] or 0
            
            # Get account count
            cursor.execute("SELECT COUNT(*) FROM accounts")
            account_count = cursor.fetchone()[0] or 0
            
            cursor.close()
            
            return {
                'customers': customer_count,
                'accounts': account_count
            }
            
        except Exception as e:
            current_app.logger.error(f"Statistics error: {e}")
            return {'customers': 0, 'accounts': 0}
