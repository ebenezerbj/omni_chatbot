-- AI Customer Service Chatbot Database Schema
-- Addresses modern communication gaps through comprehensive data structure

CREATE DATABASE IF NOT EXISTS omni_chatbot CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE omni_chatbot;

-- Normalized Customers table with comprehensive customer information
CREATE TABLE customers (
    id VARCHAR(36) PRIMARY KEY DEFAULT (UUID()),
    
    -- Personal Information
    customer_type ENUM('individual', 'corporate', 'joint', 'trust', 'organization') NOT NULL,
    title VARCHAR(10) NULL COMMENT 'Mr, Mrs, Ms, Dr, Prof, etc.',
    first_name VARCHAR(100) NULL,
    middle_name VARCHAR(100) NULL,
    surname VARCHAR(100) NULL,
    company_name VARCHAR(200) NULL,
    gender ENUM('male', 'female', 'other', 'prefer_not_to_say') NULL,
    
    -- Identification
    id_type ENUM('national_id', 'passport', 'drivers_license', 'social_security', 'tax_id', 'company_registration') NOT NULL,
    id_number VARCHAR(50) NOT NULL,
    company_number VARCHAR(50) NULL COMMENT 'Company registration number if applicable',
    date_of_birth DATE NULL,
    
    -- Address Information
    home_address TEXT NULL,
    postal_address TEXT NULL,
    country VARCHAR(100) NOT NULL,
    
    -- Contact Information
    email VARCHAR(320) NOT NULL,
    mobile_phone VARCHAR(20) NOT NULL,
    
    -- Account Information
    account_type ENUM('savings', 'checking', 'current', 'fixed_deposit', 'loan', 'credit', 'investment', 'business') NOT NULL,
    account_ownership ENUM('single', 'joint', 'corporate', 'trust', 'minor') NOT NULL,
    account_number VARCHAR(20) UNIQUE NOT NULL,
    product_name VARCHAR(100) NOT NULL,
    account_status ENUM('active', 'inactive', 'suspended', 'closed', 'pending', 'frozen') DEFAULT 'active',
    account_branch VARCHAR(100) NOT NULL,
    account_currency VARCHAR(3) DEFAULT 'GHS' COMMENT 'ISO 4217 currency code',
    account_balance DECIMAL(15,2) DEFAULT 0.00,
    
    -- System Information
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    created_by VARCHAR(36) NULL,
    updated_by VARCHAR(36) NULL,
    
    -- Indexes for performance
    INDEX idx_customer_type (customer_type),
    INDEX idx_id_number (id_number),
    INDEX idx_email (email),
    INDEX idx_mobile_phone (mobile_phone),
    INDEX idx_account_number (account_number),
    INDEX idx_account_status (account_status),
    INDEX idx_account_branch (account_branch),
    INDEX idx_surname (surname),
    INDEX idx_company_name (company_name),
    INDEX idx_created_at (created_at),
    
    -- Unique constraints
    UNIQUE KEY unique_id_per_type (id_type, id_number),
    UNIQUE KEY unique_email (email),
    
    -- Check constraints for data integrity
    CONSTRAINT chk_customer_individual CHECK (
        (customer_type = 'individual' AND first_name IS NOT NULL AND surname IS NOT NULL AND company_name IS NULL) OR
        (customer_type != 'individual')
    ),
    CONSTRAINT chk_customer_corporate CHECK (
        (customer_type = 'corporate' AND company_name IS NOT NULL AND company_number IS NOT NULL) OR
        (customer_type != 'corporate')
    ),
    CONSTRAINT chk_balance_positive CHECK (account_balance >= 0),
    CONSTRAINT chk_email_format CHECK (email REGEXP '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'),
    CONSTRAINT chk_phone_format CHECK (mobile_phone REGEXP '^[\+]?[0-9\s\-\(\)]{7,20}$')
);

-- Accounts table for Amantin Financial Services
-- Links to customers table with foreign key relationships
-- Based on provided specification: ACCOUNT.ID, ACCOUNT.TITLE.1, CATEGORY, etc.
CREATE TABLE accounts (
    -- Primary identifier
    id VARCHAR(36) PRIMARY KEY DEFAULT (UUID()) COMMENT 'ACCOUNT.ID - Unique account identifier',
    
    -- Account Basic Information from specification
    title VARCHAR(200) NOT NULL COMMENT 'ACCOUNT.TITLE.1 - Account title/name',
    category ENUM(
        'savings', 'current', 'fixed_deposit', 'loan', 'credit_card', 
        'investment', 'business', 'joint', 'trust', 'pension', 
        'foreign_currency', 'mortgage', 'overdraft', 'term_deposit'
    ) NOT NULL COMMENT 'CATEGORY - Account category/type',
    
    -- Account Management
    account_officer VARCHAR(100) NULL COMMENT 'ACCOUNT.OFFICER - Assigned account officer',
    alt_acct_id VARCHAR(50) NULL COMMENT 'ALT.ACCT.ID - Alternative account identifier',
    
    -- Account Balances (in Ghana Cedis)
    online_actual_bal DECIMAL(15,2) DEFAULT 0.00 COMMENT 'ONLINE.ACTUAL.BAL - Current balance in GHS',
    available_balance DECIMAL(15,2) DEFAULT 0.00 COMMENT 'Available balance for transactions',
    
    -- Account Status
    inactiv_marker ENUM('active', 'inactive', 'dormant', 'suspended', 'closed') DEFAULT 'active' COMMENT 'INACTIV.MARKER - Account activity status',
    co_code VARCHAR(10) DEFAULT '001' COMMENT 'CO.CODE - Company/branch code',
    
    -- Communication Preferences
    sms_subscribe BOOLEAN DEFAULT TRUE COMMENT 'SMS.SUBSCRIBE - SMS notification subscription',
    
    -- Foreign Key Relationships to customers table
    customer_id VARCHAR(36) NOT NULL COMMENT 'Primary link to customers table',
    primary_holder_id VARCHAR(36) NULL COMMENT 'Primary account holder from customers table',
    joint_holder_id VARCHAR(36) NULL COMMENT 'Joint account holder (if applicable)',
    
    -- Account Details
    account_number VARCHAR(20) UNIQUE NOT NULL COMMENT 'Unique account number',
    iban VARCHAR(34) NULL COMMENT 'International Bank Account Number',
    currency_code VARCHAR(3) DEFAULT 'GHS' COMMENT 'Ghana Cedis currency',
    
    -- Account Limits
    daily_transaction_limit DECIMAL(15,2) DEFAULT 10000.00 COMMENT 'Daily limit in GHS',
    monthly_transaction_limit DECIMAL(15,2) DEFAULT 100000.00 COMMENT 'Monthly limit in GHS',
    overdraft_limit DECIMAL(15,2) DEFAULT 0.00 COMMENT 'Overdraft limit',
    minimum_balance DECIMAL(15,2) DEFAULT 0.00 COMMENT 'Minimum balance required',
    
    -- Dates
    account_opening_date DATE NOT NULL DEFAULT (CURRENT_DATE),
    last_transaction_date DATETIME NULL,
    account_closure_date DATE NULL,
    
    -- System Information
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    created_by VARCHAR(36) NULL,
    updated_by VARCHAR(36) NULL,
    version_number INT DEFAULT 1,
    is_deleted BOOLEAN DEFAULT FALSE,
    
    -- Foreign Key Constraints
    CONSTRAINT fk_accounts_customer 
        FOREIGN KEY (customer_id) 
        REFERENCES customers(id) 
        ON DELETE RESTRICT ON UPDATE CASCADE,
        
    CONSTRAINT fk_accounts_primary_holder 
        FOREIGN KEY (primary_holder_id) 
        REFERENCES customers(id) 
        ON DELETE RESTRICT ON UPDATE CASCADE,
        
    CONSTRAINT fk_accounts_joint_holder 
        FOREIGN KEY (joint_holder_id) 
        REFERENCES customers(id) 
        ON DELETE SET NULL ON UPDATE CASCADE,
    
    -- Business Logic Constraints
    CONSTRAINT chk_accounts_balance_positive CHECK (online_actual_bal >= 0 OR overdraft_limit > 0),
    CONSTRAINT chk_accounts_limits_positive CHECK (
        daily_transaction_limit >= 0 AND 
        monthly_transaction_limit >= daily_transaction_limit AND
        overdraft_limit >= 0
    ),
    CONSTRAINT chk_accounts_opening_before_closure CHECK (
        account_closure_date IS NULL OR account_closure_date >= account_opening_date
    ),
    
    -- Unique Constraints
    UNIQUE KEY unique_account_number (account_number),
    UNIQUE KEY unique_alt_acct_id (alt_acct_id),
    
    -- Indexes for performance
    INDEX idx_accounts_customer_id (customer_id),
    INDEX idx_accounts_account_officer (account_officer),
    INDEX idx_accounts_category (category),
    INDEX idx_accounts_inactiv_marker (inactiv_marker),
    INDEX idx_accounts_co_code (co_code),
    INDEX idx_accounts_opening_date (account_opening_date),
    INDEX idx_accounts_primary_holder (primary_holder_id),
    INDEX idx_accounts_joint_holder (joint_holder_id)
    
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci 
COMMENT='Accounts table for Amantin Financial Services - Links to customers table';

-- Users table for customers, agents, and admins
CREATE TABLE users (
    id VARCHAR(36) PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NULL,
    full_name VARCHAR(200) NOT NULL,
    phone_number VARCHAR(20) NULL,
    user_type ENUM('customer', 'agent', 'admin', 'guest') DEFAULT 'customer',
    
    -- Profile information
    preferred_language VARCHAR(5) DEFAULT 'en',
    timezone VARCHAR(50) DEFAULT 'UTC',
    avatar_url VARCHAR(500) NULL,
    
    -- Customer service preferences
    preferred_contact_method ENUM('chat', 'email', 'phone') DEFAULT 'chat',
    communication_style ENUM('formal', 'casual', 'technical') DEFAULT 'casual',
    
    -- Account status
    is_active BOOLEAN DEFAULT TRUE,
    is_verified BOOLEAN DEFAULT FALSE,
    last_login DATETIME NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_username (username),
    INDEX idx_email (email),
    INDEX idx_user_type (user_type),
    INDEX idx_active (is_active)
);

-- Conversations table for chat sessions
CREATE TABLE conversations (
    id VARCHAR(36) PRIMARY KEY,
    user_id VARCHAR(36) NOT NULL,
    session_id VARCHAR(100) NULL,
    
    -- Conversation metadata
    title VARCHAR(200) NULL,
    status ENUM('active', 'resolved', 'escalated', 'abandoned') DEFAULT 'active',
    priority ENUM('low', 'medium', 'high', 'urgent') DEFAULT 'medium',
    category VARCHAR(100) NULL,
    
    -- AI and context information
    context_data JSON NULL,
    sentiment_score FLOAT NULL,
    satisfaction_score FLOAT NULL,
    
    -- Communication gap analysis
    communication_gaps JSON NULL,
    resolution_effectiveness FLOAT NULL,
    
    -- Timestamps
    started_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    ended_at DATETIME NULL,
    last_activity DATETIME DEFAULT CURRENT_TIMESTAMP,
    
    -- Agent assignment
    assigned_agent_id VARCHAR(36) NULL,
    escalated_at DATETIME NULL,
    
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (assigned_agent_id) REFERENCES users(id) ON DELETE SET NULL,
    
    INDEX idx_user_id (user_id),
    INDEX idx_status (status),
    INDEX idx_started_at (started_at),
    INDEX idx_category (category),
    INDEX idx_assigned_agent (assigned_agent_id)
);

-- Messages table for individual chat messages
CREATE TABLE messages (
    id VARCHAR(36) PRIMARY KEY,
    conversation_id VARCHAR(36) NOT NULL,
    
    -- Message content
    content TEXT NOT NULL,
    message_type ENUM('user', 'bot', 'agent', 'system') NOT NULL,
    
    -- AI processing results
    intent VARCHAR(100) NULL,
    entities JSON NULL,
    sentiment ENUM('positive', 'negative', 'neutral') NULL,
    sentiment_score FLOAT NULL,
    confidence_score FLOAT NULL,
    
    -- Communication analysis
    communication_issues JSON NULL,
    clarity_score FLOAT NULL,
    urgency_detected BOOLEAN DEFAULT FALSE,
    
    -- Message metadata
    language VARCHAR(5) DEFAULT 'en',
    is_escalation_trigger BOOLEAN DEFAULT FALSE,
    requires_human_review BOOLEAN DEFAULT FALSE,
    
    -- Response metadata
    response_source VARCHAR(100) NULL,
    response_time FLOAT NULL,
    
    -- Timestamps
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    processed_at DATETIME NULL,
    
    FOREIGN KEY (conversation_id) REFERENCES conversations(id) ON DELETE CASCADE,
    
    INDEX idx_conversation_created (conversation_id, created_at),
    INDEX idx_message_type_created (message_type, created_at),
    INDEX idx_intent_created (intent, created_at),
    INDEX idx_sentiment (sentiment),
    FULLTEXT INDEX idx_content (content)
);

-- Support tickets for escalated issues
CREATE TABLE support_tickets (
    id VARCHAR(36) PRIMARY KEY,
    ticket_number VARCHAR(20) UNIQUE NOT NULL,
    user_id VARCHAR(36) NOT NULL,
    conversation_id VARCHAR(36) NULL,
    
    -- Ticket information
    subject VARCHAR(200) NOT NULL,
    description TEXT NOT NULL,
    category VARCHAR(100) NOT NULL,
    priority ENUM('low', 'medium', 'high', 'urgent') DEFAULT 'medium',
    status ENUM('open', 'in_progress', 'resolved', 'closed') DEFAULT 'open',
    
    -- Assignment
    assigned_agent_id VARCHAR(36) NULL,
    department VARCHAR(100) NULL,
    
    -- Communication gap analysis
    escalation_reason VARCHAR(500) NULL,
    communication_breakdown JSON NULL,
    ai_failure_points JSON NULL,
    
    -- Resolution tracking
    resolution TEXT NULL,
    resolution_time INT NULL,
    customer_satisfaction INT NULL,
    
    -- Timestamps
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    resolved_at DATETIME NULL,
    
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (conversation_id) REFERENCES conversations(id) ON DELETE SET NULL,
    FOREIGN KEY (assigned_agent_id) REFERENCES users(id) ON DELETE SET NULL,
    
    INDEX idx_ticket_number (ticket_number),
    INDEX idx_user_id (user_id),
    INDEX idx_status (status),
    INDEX idx_category (category),
    INDEX idx_assigned_agent (assigned_agent_id),
    INDEX idx_created_at (created_at)
);

-- Knowledge base for chatbot responses
CREATE TABLE knowledge_base (
    id VARCHAR(36) PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    category VARCHAR(100) NOT NULL,
    
    -- Content metadata
    keywords JSON NULL,
    intents JSON NULL,
    language VARCHAR(5) DEFAULT 'en',
    
    -- Usage tracking
    usage_count INT DEFAULT 0,
    effectiveness_score FLOAT NULL,
    last_used DATETIME NULL,
    
    -- Content management
    is_active BOOLEAN DEFAULT TRUE,
    created_by VARCHAR(36) NULL,
    approved_by VARCHAR(36) NULL,
    
    -- Timestamps
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (created_by) REFERENCES users(id) ON DELETE SET NULL,
    FOREIGN KEY (approved_by) REFERENCES users(id) ON DELETE SET NULL,
    
    INDEX idx_category_active (category, is_active),
    INDEX idx_language (language),
    FULLTEXT INDEX idx_title_content (title, content)
);

-- Feedback for user ratings and comments
CREATE TABLE feedback (
    id VARCHAR(36) PRIMARY KEY,
    user_id VARCHAR(36) NOT NULL,
    conversation_id VARCHAR(36) NULL,
    message_id VARCHAR(36) NULL,
    
    -- Feedback content
    rating INT NOT NULL,
    comment TEXT NULL,
    feedback_type ENUM('conversation', 'response', 'overall_experience') DEFAULT 'response',
    
    -- Communication assessment
    communication_clarity INT NULL,
    response_helpfulness INT NULL,
    resolution_satisfaction INT NULL,
    
    -- Improvement suggestions
    improvement_areas JSON NULL,
    suggested_response TEXT NULL,
    
    -- Timestamps
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (conversation_id) REFERENCES conversations(id) ON DELETE SET NULL,
    FOREIGN KEY (message_id) REFERENCES messages(id) ON DELETE SET NULL,
    
    INDEX idx_user_id (user_id),
    INDEX idx_rating (rating),
    INDEX idx_feedback_type (feedback_type),
    INDEX idx_created_at (created_at)
);

-- Analytics for tracking performance and communication gaps
CREATE TABLE analytics (
    id VARCHAR(36) PRIMARY KEY,
    date DATE NOT NULL,
    
    -- Conversation metrics
    total_conversations INT DEFAULT 0,
    successful_resolutions INT DEFAULT 0,
    escalated_conversations INT DEFAULT 0,
    abandoned_conversations INT DEFAULT 0,
    
    -- Communication gap metrics
    communication_failures INT DEFAULT 0,
    misunderstood_queries INT DEFAULT 0,
    unclear_responses INT DEFAULT 0,
    cultural_communication_issues INT DEFAULT 0,
    
    -- Performance metrics
    average_response_time FLOAT NULL,
    average_resolution_time FLOAT NULL,
    average_satisfaction_score FLOAT NULL,
    
    -- AI metrics
    ai_accuracy_score FLOAT NULL,
    intent_recognition_accuracy FLOAT NULL,
    sentiment_analysis_accuracy FLOAT NULL,
    
    -- Language and demographics
    language_distribution JSON NULL,
    user_type_distribution JSON NULL,
    peak_hours JSON NULL,
    
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    
    UNIQUE KEY unique_date (date),
    INDEX idx_date (date)
);

-- Insert initial data

-- Create admin user
INSERT INTO users (id, username, email, full_name, user_type, is_active, is_verified) VALUES
(UUID(), 'admin', 'admin@omnichatbot.com', 'System Administrator', 'admin', TRUE, TRUE);

-- Create sample agent
INSERT INTO users (id, username, email, full_name, user_type, is_active, is_verified) VALUES
(UUID(), 'agent1', 'agent1@omnichatbot.com', 'Customer Service Agent', 'agent', TRUE, TRUE);

-- Sample knowledge base entries
INSERT INTO knowledge_base (id, title, content, category, keywords, intents, is_active) VALUES
(UUID(), 'Welcome Message', 'Hello! I am your AI customer service assistant. How can I help you today?', 'greetings', 
 '["welcome", "hello", "greeting", "help"]', '["greeting", "welcome"]', TRUE),

(UUID(), 'Business Hours', 'Our customer service is available 24/7 through this chat system. For phone support, we are available Monday to Friday, 9 AM to 6 PM EST.', 'general_info', 
 '["hours", "time", "available", "phone", "support"]', '["business_hours", "contact_info"]', TRUE),

(UUID(), 'Password Reset', 'To reset your password, please visit our login page and click "Forgot Password". Enter your email address and we will send you a reset link.', 'account', 
 '["password", "reset", "forgot", "login", "email"]', '["password_reset", "account_help"]', TRUE),

(UUID(), 'Order Status', 'To check your order status, please provide your order number. I can look up the current status and tracking information for you.', 'orders', 
 '["order", "status", "tracking", "shipment", "delivery"]', '["order_inquiry", "tracking"]', TRUE),

(UUID(), 'Refund Policy', 'We offer full refunds within 30 days of purchase for unused items in original condition. Digital products are non-refundable after download.', 'billing', 
 '["refund", "return", "money", "back", "policy"]', '["refund_inquiry", "return_policy"]', TRUE);

-- Sample analytics data for today
INSERT INTO analytics (id, date, total_conversations, successful_resolutions, communication_failures) VALUES
(UUID(), CURDATE(), 0, 0, 0);
