"""
Database models for the AI Customer Service Chatbot
Addresses modern communication gaps through comprehensive data modeling
"""

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone
from sqlalchemy import Index, Text, JSON
from werkzeug.security import generate_password_hash, check_password_hash
import uuid

db = SQLAlchemy()

class User(db.Model):
    """User model for customers and agents"""
    __tablename__ = 'users'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=True)  # Nullable for guest users
    full_name = db.Column(db.String(200), nullable=False)
    phone_number = db.Column(db.String(20), nullable=True)
    user_type = db.Column(db.Enum('customer', 'agent', 'admin', 'guest'), default='customer')
    
    # Profile information
    preferred_language = db.Column(db.String(5), default='en')
    timezone = db.Column(db.String(50), default='UTC')
    avatar_url = db.Column(db.String(500), nullable=True)
    
    # Customer service preferences
    preferred_contact_method = db.Column(db.Enum('chat', 'email', 'phone'), default='chat')
    communication_style = db.Column(db.Enum('formal', 'casual', 'technical'), default='casual')
    
    # Account status
    is_active = db.Column(db.Boolean, default=True)
    is_verified = db.Column(db.Boolean, default=False)
    last_login = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    conversations = db.relationship('Conversation', foreign_keys='Conversation.user_id', backref='user', lazy=True)
    assigned_conversations = db.relationship('Conversation', foreign_keys='Conversation.assigned_agent_id', backref='assigned_agent', lazy=True)
    tickets = db.relationship('SupportTicket', foreign_keys='SupportTicket.user_id', backref='user', lazy=True)
    assigned_tickets = db.relationship('SupportTicket', foreign_keys='SupportTicket.assigned_agent_id', backref='assigned_agent', lazy=True)
    feedback = db.relationship('Feedback', backref='user', lazy=True)
    
    def set_password(self, password):
        """Set password hash"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check password"""
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'full_name': self.full_name,
            'user_type': self.user_type,
            'preferred_language': self.preferred_language,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Conversation(db.Model):
    """Conversation model for chat sessions"""
    __tablename__ = 'conversations'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    session_id = db.Column(db.String(100), nullable=True)  # For anonymous users
    
    # Conversation metadata
    title = db.Column(db.String(200), nullable=True)
    status = db.Column(db.Enum('active', 'resolved', 'escalated', 'abandoned'), default='active')
    priority = db.Column(db.Enum('low', 'medium', 'high', 'urgent'), default='medium')
    category = db.Column(db.String(100), nullable=True)
    
    # AI and context information
    context_data = db.Column(JSON, nullable=True)  # Stores conversation context
    sentiment_score = db.Column(db.Float, nullable=True)  # Overall conversation sentiment
    satisfaction_score = db.Column(db.Float, nullable=True)  # User satisfaction (1-5)
    
    # Communication gap analysis
    communication_gaps = db.Column(JSON, nullable=True)  # Identified gaps
    resolution_effectiveness = db.Column(db.Float, nullable=True)  # How effective was resolution
    
    # Timestamps
    started_at = db.Column(db.DateTime, default=datetime.utcnow)
    ended_at = db.Column(db.DateTime, nullable=True)
    last_activity = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Agent assignment
    assigned_agent_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=True)
    escalated_at = db.Column(db.DateTime, nullable=True)
    
    # Relationships
    messages = db.relationship('Message', backref='conversation', lazy=True, order_by='Message.created_at')
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'status': self.status,
            'priority': self.priority,
            'category': self.category,
            'sentiment_score': self.sentiment_score,
            'satisfaction_score': self.satisfaction_score,
            'started_at': self.started_at.isoformat() if self.started_at else None,
            'ended_at': self.ended_at.isoformat() if self.ended_at else None,
            'message_count': len(self.messages)
        }

class Message(db.Model):
    """Message model for individual chat messages"""
    __tablename__ = 'messages'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    conversation_id = db.Column(db.String(36), db.ForeignKey('conversations.id'), nullable=False)
    
    # Message content
    content = db.Column(Text, nullable=False)
    message_type = db.Column(db.Enum('user', 'bot', 'agent', 'system'), nullable=False)
    
    # AI processing results
    intent = db.Column(db.String(100), nullable=True)
    entities = db.Column(JSON, nullable=True)  # Extracted entities
    sentiment = db.Column(db.Enum('positive', 'negative', 'neutral'), nullable=True)
    sentiment_score = db.Column(db.Float, nullable=True)  # -1 to 1
    confidence_score = db.Column(db.Float, nullable=True)  # 0 to 1
    
    # Communication analysis
    communication_issues = db.Column(JSON, nullable=True)  # Detected communication problems
    clarity_score = db.Column(db.Float, nullable=True)  # How clear is the message
    urgency_detected = db.Column(db.Boolean, default=False)
    
    # Message metadata
    language = db.Column(db.String(5), default='en')
    is_escalation_trigger = db.Column(db.Boolean, default=False)
    requires_human_review = db.Column(db.Boolean, default=False)
    
    # Response metadata (for bot messages)
    response_source = db.Column(db.String(100), nullable=True)  # 'knowledge_base', 'ai_model', 'template'
    response_time = db.Column(db.Float, nullable=True)  # Response time in seconds
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    processed_at = db.Column(db.DateTime, nullable=True)
    
    # Indexes for better query performance
    __table_args__ = (
        Index('idx_conversation_created', 'conversation_id', 'created_at'),
        Index('idx_message_type_created', 'message_type', 'created_at'),
        Index('idx_intent_created', 'intent', 'created_at'),
    )
    
    def to_dict(self):
        return {
            'id': self.id,
            'content': self.content,
            'message_type': self.message_type,
            'intent': self.intent,
            'sentiment': self.sentiment,
            'sentiment_score': self.sentiment_score,
            'confidence_score': self.confidence_score,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'language': self.language
        }

class SupportTicket(db.Model):
    """Support ticket model for escalated issues"""
    __tablename__ = 'support_tickets'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    ticket_number = db.Column(db.String(20), unique=True, nullable=False)
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    conversation_id = db.Column(db.String(36), db.ForeignKey('conversations.id'), nullable=True)
    
    # Ticket information
    subject = db.Column(db.String(200), nullable=False)
    description = db.Column(Text, nullable=False)
    category = db.Column(db.String(100), nullable=False)
    priority = db.Column(db.Enum('low', 'medium', 'high', 'urgent'), default='medium')
    status = db.Column(db.Enum('open', 'in_progress', 'resolved', 'closed'), default='open')
    
    # Assignment
    assigned_agent_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=True)
    department = db.Column(db.String(100), nullable=True)
    
    # Communication gap analysis
    escalation_reason = db.Column(db.String(500), nullable=True)
    communication_breakdown = db.Column(JSON, nullable=True)  # What caused the escalation
    ai_failure_points = db.Column(JSON, nullable=True)  # Where AI failed to help
    
    # Resolution tracking
    resolution = db.Column(Text, nullable=True)
    resolution_time = db.Column(db.Integer, nullable=True)  # Time to resolve in minutes
    customer_satisfaction = db.Column(db.Integer, nullable=True)  # 1-5 rating
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    resolved_at = db.Column(db.DateTime, nullable=True)
    
    # Relationships
    conversation = db.relationship('Conversation', foreign_keys=[conversation_id])
    
    def generate_ticket_number(self):
        """Generate unique ticket number"""
        import random
        import string
        prefix = 'TKT'
        suffix = ''.join(random.choices(string.digits, k=6))
        return f"{prefix}-{suffix}"
    
    def to_dict(self):
        return {
            'id': self.id,
            'ticket_number': self.ticket_number,
            'subject': self.subject,
            'category': self.category,
            'priority': self.priority,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'resolved_at': self.resolved_at.isoformat() if self.resolved_at else None
        }

class KnowledgeBase(db.Model):
    """Knowledge base for chatbot responses"""
    __tablename__ = 'knowledge_base'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(Text, nullable=False)
    category = db.Column(db.String(100), nullable=False)
    
    # Content metadata
    keywords = db.Column(JSON, nullable=True)  # Search keywords
    intents = db.Column(JSON, nullable=True)  # Associated intents
    language = db.Column(db.String(5), default='en')
    
    # Usage tracking
    usage_count = db.Column(db.Integer, default=0)
    effectiveness_score = db.Column(db.Float, nullable=True)  # How effective is this content
    last_used = db.Column(db.DateTime, nullable=True)
    
    # Content management
    is_active = db.Column(db.Boolean, default=True)
    created_by = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=True)
    approved_by = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=True)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Indexes
    __table_args__ = (
        Index('idx_category_active', 'category', 'is_active'),
        Index('idx_keywords', 'keywords'),
    )
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'category': self.category,
            'usage_count': self.usage_count,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Feedback(db.Model):
    """Feedback model for user ratings and comments"""
    __tablename__ = 'feedback'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    conversation_id = db.Column(db.String(36), db.ForeignKey('conversations.id'), nullable=True)
    message_id = db.Column(db.String(36), db.ForeignKey('messages.id'), nullable=True)
    
    # Feedback content
    rating = db.Column(db.Integer, nullable=False)  # 1-5 rating
    comment = db.Column(Text, nullable=True)
    feedback_type = db.Column(db.Enum('conversation', 'response', 'overall_experience'), default='response')
    
    # Communication assessment
    communication_clarity = db.Column(db.Integer, nullable=True)  # 1-5
    response_helpfulness = db.Column(db.Integer, nullable=True)  # 1-5
    resolution_satisfaction = db.Column(db.Integer, nullable=True)  # 1-5
    
    # Improvement suggestions
    improvement_areas = db.Column(JSON, nullable=True)
    suggested_response = db.Column(Text, nullable=True)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'rating': self.rating,
            'comment': self.comment,
            'feedback_type': self.feedback_type,
            'communication_clarity': self.communication_clarity,
            'response_helpfulness': self.response_helpfulness,
            'resolution_satisfaction': self.resolution_satisfaction,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Analytics(db.Model):
    """Analytics model for tracking chatbot performance and communication gaps"""
    __tablename__ = 'analytics'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    date = db.Column(db.Date, nullable=False)
    
    # Conversation metrics
    total_conversations = db.Column(db.Integer, default=0)
    successful_resolutions = db.Column(db.Integer, default=0)
    escalated_conversations = db.Column(db.Integer, default=0)
    abandoned_conversations = db.Column(db.Integer, default=0)
    
    # Communication gap metrics
    communication_failures = db.Column(db.Integer, default=0)
    misunderstood_queries = db.Column(db.Integer, default=0)
    unclear_responses = db.Column(db.Integer, default=0)
    cultural_communication_issues = db.Column(db.Integer, default=0)
    
    # Performance metrics
    average_response_time = db.Column(db.Float, nullable=True)
    average_resolution_time = db.Column(db.Float, nullable=True)
    average_satisfaction_score = db.Column(db.Float, nullable=True)
    
    # AI metrics
    ai_accuracy_score = db.Column(db.Float, nullable=True)
    intent_recognition_accuracy = db.Column(db.Float, nullable=True)
    sentiment_analysis_accuracy = db.Column(db.Float, nullable=True)
    
    # Language and demographics
    language_distribution = db.Column(JSON, nullable=True)
    user_type_distribution = db.Column(JSON, nullable=True)
    peak_hours = db.Column(JSON, nullable=True)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Indexes
    __table_args__ = (
        Index('idx_date', 'date'),
    )
    
    def to_dict(self):
        return {
            'id': self.id,
            'date': self.date.isoformat() if self.date else None,
            'total_conversations': self.total_conversations,
            'successful_resolutions': self.successful_resolutions,
            'escalated_conversations': self.escalated_conversations,
            'average_satisfaction_score': self.average_satisfaction_score,
            'communication_failures': self.communication_failures,
            'ai_accuracy_score': self.ai_accuracy_score
        }
