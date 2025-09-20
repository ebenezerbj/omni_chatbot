-- Accounts Table for Amantin Financial Services
-- Related to customers table with foreign key relationships

-- Drop table if exists for clean creation
DROP TABLE IF EXISTS accounts;

-- Create accounts table with comprehensive structure
CREATE TABLE accounts (
    -- Primary identifier
    id VARCHAR(36) PRIMARY KEY DEFAULT (UUID()) COMMENT 'ACCOUNT.ID - Unique account identifier',
    
    -- Account Basic Information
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
    online_actual_bal DECIMAL(15,2) DEFAULT 0.00 COMMENT 'ONLINE.ACTUAL.BAL - Current online balance in GHS',
    available_balance DECIMAL(15,2) DEFAULT 0.00 COMMENT 'Available balance for transactions',
    ledger_balance DECIMAL(15,2) DEFAULT 0.00 COMMENT 'Book balance including pending transactions',
    
    -- Account Status
    inactiv_marker ENUM('active', 'inactive', 'dormant', 'suspended', 'closed') DEFAULT 'active' COMMENT 'INACTIV.MARKER - Account activity status',
    co_code VARCHAR(10) DEFAULT '001' COMMENT 'CO.CODE - Company/branch code',
    
    -- Communication Preferences
    sms_subscribe BOOLEAN DEFAULT TRUE COMMENT 'SMS.SUBSCRIBE - SMS notification subscription status',
    email_subscribe BOOLEAN DEFAULT TRUE COMMENT 'Email notification subscription',
    mobile_banking_active BOOLEAN DEFAULT FALSE COMMENT 'Mobile banking service status',
    internet_banking_active BOOLEAN DEFAULT FALSE COMMENT 'Internet banking service status',
    
    -- Foreign Key Relationships
    customer_id VARCHAR(36) NOT NULL COMMENT 'Link to customers table',
    primary_holder_id VARCHAR(36) NULL COMMENT 'Primary account holder from customers table',
    joint_holder_id VARCHAR(36) NULL COMMENT 'Joint account holder from customers table (if applicable)',
    
    -- Account Details
    account_number VARCHAR(20) UNIQUE NOT NULL COMMENT 'Human-readable account number',
    iban VARCHAR(34) NULL COMMENT 'International Bank Account Number',
    swift_code VARCHAR(11) DEFAULT 'AMANTIGH' COMMENT 'SWIFT code for international transfers',
    currency_code VARCHAR(3) DEFAULT 'GHS' COMMENT 'Account currency (Ghana Cedis)',
    
    -- Account Limits and Settings
    daily_transaction_limit DECIMAL(15,2) DEFAULT 10000.00 COMMENT 'Daily transaction limit in GHS',
    monthly_transaction_limit DECIMAL(15,2) DEFAULT 100000.00 COMMENT 'Monthly transaction limit in GHS',
    overdraft_limit DECIMAL(15,2) DEFAULT 0.00 COMMENT 'Approved overdraft limit',
    minimum_balance DECIMAL(15,2) DEFAULT 0.00 COMMENT 'Minimum required balance',
    
    -- Interest and Charges
    interest_rate DECIMAL(5,4) DEFAULT 0.0000 COMMENT 'Current interest rate (percentage)',
    last_interest_date DATE NULL COMMENT 'Last interest calculation date',
    service_charge DECIMAL(10,2) DEFAULT 0.00 COMMENT 'Monthly service charge',
    
    -- Account Dates
    account_opening_date DATE NOT NULL DEFAULT (CURRENT_DATE) COMMENT 'Date account was opened',
    last_transaction_date DATETIME NULL COMMENT 'Last transaction timestamp',
    account_closure_date DATE NULL COMMENT 'Date account was closed (if applicable)',
    maturity_date DATE NULL COMMENT 'Maturity date for fixed deposits/loans',
    
    -- System Information
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT 'Record creation timestamp',
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT 'Last update timestamp',
    created_by VARCHAR(36) NULL COMMENT 'User who created the record',
    updated_by VARCHAR(36) NULL COMMENT 'User who last updated the record',
    
    -- Audit trail
    version_number INT DEFAULT 1 COMMENT 'Record version for optimistic locking',
    is_deleted BOOLEAN DEFAULT FALSE COMMENT 'Soft delete flag',
    deletion_reason VARCHAR(500) NULL COMMENT 'Reason for account deletion/closure',
    
    -- Performance Indexes
    INDEX idx_customer_id (customer_id),
    INDEX idx_account_number (account_number),
    INDEX idx_category (category),
    INDEX idx_account_officer (account_officer),
    INDEX idx_alt_acct_id (alt_acct_id),
    INDEX idx_inactiv_marker (inactiv_marker),
    INDEX idx_co_code (co_code),
    INDEX idx_opening_date (account_opening_date),
    INDEX idx_last_transaction (last_transaction_date),
    INDEX idx_primary_holder (primary_holder_id),
    INDEX idx_joint_holder (joint_holder_id),
    INDEX idx_currency (currency_code),
    INDEX idx_created_at (created_at),
    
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
    CONSTRAINT chk_balance_positive CHECK (online_actual_bal >= 0 OR overdraft_limit > 0),
    CONSTRAINT chk_available_balance CHECK (available_balance >= 0 OR overdraft_limit > 0),
    CONSTRAINT chk_ledger_balance CHECK (ledger_balance >= -overdraft_limit),
    CONSTRAINT chk_limits_positive CHECK (
        daily_transaction_limit >= 0 AND 
        monthly_transaction_limit >= daily_transaction_limit AND
        overdraft_limit >= 0
    ),
    CONSTRAINT chk_interest_rate CHECK (interest_rate >= 0 AND interest_rate <= 1.0),
    CONSTRAINT chk_opening_before_closure CHECK (
        account_closure_date IS NULL OR account_closure_date >= account_opening_date
    ),
    CONSTRAINT chk_account_number_format CHECK (
        account_number REGEXP '^[0-9]{10,20}$'
    ),
    CONSTRAINT chk_iban_format CHECK (
        iban IS NULL OR iban REGEXP '^[A-Z]{2}[0-9]{2}[A-Z0-9]{4}[0-9]{7}([A-Z0-9]?){0,16}$'
    ),
    
    -- Unique Constraints
    UNIQUE KEY unique_account_number (account_number),
    UNIQUE KEY unique_alt_acct_id (alt_acct_id),
    UNIQUE KEY unique_iban (iban)
);

-- Create triggers for audit trail
DELIMITER //

CREATE TRIGGER accounts_before_update
    BEFORE UPDATE ON accounts
    FOR EACH ROW
BEGIN
    SET NEW.version_number = OLD.version_number + 1;
    SET NEW.updated_at = CURRENT_TIMESTAMP;
END//

CREATE TRIGGER accounts_before_insert
    BEFORE INSERT ON accounts
    FOR EACH ROW
BEGIN
    -- Generate account number if not provided
    IF NEW.account_number IS NULL OR NEW.account_number = '' THEN
        SET NEW.account_number = CONCAT('AMT', LPAD(FLOOR(RAND() * 999999999999), 12, '0'));
    END IF;
    
    -- Set default primary holder
    IF NEW.primary_holder_id IS NULL THEN
        SET NEW.primary_holder_id = NEW.customer_id;
    END IF;
END//

DELIMITER ;

-- Create view for account summary with customer information
CREATE VIEW account_summary AS
SELECT 
    a.id,
    a.account_number,
    a.title,
    a.category,
    a.online_actual_bal,
    a.available_balance,
    a.inactiv_marker,
    a.co_code,
    a.sms_subscribe,
    a.account_officer,
    -- Primary customer info
    CONCAT(c.title, ' ', c.first_name, ' ', c.surname) as primary_customer_name,
    c.email as primary_customer_email,
    c.mobile_phone as primary_customer_phone,
    c.customer_type,
    -- Joint holder info (if applicable)
    CONCAT(jc.title, ' ', jc.first_name, ' ', jc.surname) as joint_customer_name,
    jc.email as joint_customer_email,
    -- Account dates
    a.account_opening_date,
    a.last_transaction_date,
    a.created_at
FROM accounts a
LEFT JOIN customers c ON a.primary_holder_id = c.id
LEFT JOIN customers jc ON a.joint_holder_id = jc.id
WHERE a.is_deleted = FALSE;

-- Insert sample accounts data for testing
INSERT INTO accounts (
    customer_id, primary_holder_id, title, category, account_officer, 
    alt_acct_id, online_actual_bal, account_number, co_code, 
    sms_subscribe, daily_transaction_limit
) VALUES 
-- Sample accounts (will need actual customer IDs)
(
    (SELECT id FROM customers LIMIT 1), 
    (SELECT id FROM customers LIMIT 1), 
    'Amantin Savings Account', 
    'savings', 
    'John Mensah',
    'ALT001', 
    5000.00, 
    'AMT1000000001', 
    '001', 
    TRUE, 
    5000.00
),
(
    (SELECT id FROM customers LIMIT 1 OFFSET 0), 
    (SELECT id FROM customers LIMIT 1 OFFSET 0), 
    'Business Current Account', 
    'business', 
    'Mary Asante',
    'ALT002', 
    25000.00, 
    'AMT2000000001', 
    '001', 
    TRUE, 
    20000.00
);

-- Add comments for documentation
ALTER TABLE accounts COMMENT = 'Comprehensive accounts table for Amantin Financial Services linking to customers table';
