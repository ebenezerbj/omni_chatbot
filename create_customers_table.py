#!/usr/bin/env python3
"""
Script to create the normalized customers table in the database
"""

import pymysql
from pymysql import Error
import sys

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'omni_chatbot',
    'port': 3306,
    'charset': 'utf8mb4'
}

def create_customers_table():
    """Create the normalized customers table"""
    connection = None
    cursor = None
    
    try:
        # Connect to MySQL
        print("Connecting to MySQL database...")
        connection = pymysql.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        # Create the customers table
        print("Creating customers table...")
        
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS customers (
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
            CONSTRAINT chk_email_format CHECK (email REGEXP '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\\\.[A-Za-z]{2,}$'),
            CONSTRAINT chk_phone_format CHECK (mobile_phone REGEXP '^[\\\\+]?[0-9\\\\s\\\\-\\\\(\\\\)]{7,20}$')
        )
        """
        
        cursor.execute(create_table_sql)
        print("✅ Customers table created successfully!")
        
        # Show table structure
        print("\n📋 Table structure:")
        cursor.execute("DESCRIBE customers")
        columns = cursor.fetchall()
        
        print(f"{'Field':<20} {'Type':<30} {'Null':<5} {'Key':<5} {'Default':<15} {'Extra':<15}")
        print("-" * 90)
        for column in columns:
            field, type_, null, key, default, extra = column
            print(f"{field:<20} {type_:<30} {null:<5} {key:<5} {str(default):<15} {extra:<15}")
        
        # Create some sample data
        print("\n🔄 Creating sample customer data...")
        
        sample_customers = [
            {
                'customer_type': 'individual',
                'title': 'Mr',
                'first_name': 'John',
                'middle_name': 'David',
                'surname': 'Smith',
                'company_name': None,
                'gender': 'male',
                'id_type': 'national_id',
                'id_number': 'ID123456789',
                'company_number': None,
                'date_of_birth': '1985-03-15',
                'home_address': '123 Main Street, Downtown',
                'postal_address': 'PO Box 123, City Center',
                'country': 'United States',
                'email': 'john.smith@email.com',
                'mobile_phone': '+1-555-0123',
                'account_type': 'savings',
                'account_ownership': 'single',
                'account_number': 'ACC001234567890',
                'product_name': 'Premium Savings Account',
                'account_status': 'active',
                'account_branch': 'Main Branch',
                'account_currency': 'GHS',
                'account_balance': 15000.50
            },
            {
                'customer_type': 'corporate',
                'title': None,
                'first_name': None,
                'middle_name': None,
                'surname': None,
                'company_name': 'Tech Solutions Inc',
                'gender': None,
                'id_type': 'company_registration',
                'id_number': 'CR987654321',
                'company_number': 'CN789456123',
                'date_of_birth': None,
                'home_address': '456 Business Ave, Corporate District',
                'postal_address': 'PO Box 456, Business Center',
                'country': 'United States',
                'email': 'finance@techsolutions.com',
                'mobile_phone': '+1-555-0456',
                'account_type': 'business',
                'account_ownership': 'corporate',
                'account_number': 'ACC001234567891',
                'product_name': 'Corporate Business Account',
                'account_status': 'active',
                'account_branch': 'Business Branch',
                'account_currency': 'GHS',
                'account_balance': 250000.00
            }
        ]
        
        insert_sql = """
        INSERT INTO customers (
            customer_type, title, first_name, middle_name, surname, company_name, gender,
            id_type, id_number, company_number, date_of_birth, home_address, postal_address,
            country, email, mobile_phone, account_type, account_ownership, account_number,
            product_name, account_status, account_branch, account_currency, account_balance
        ) VALUES (
            %(customer_type)s, %(title)s, %(first_name)s, %(middle_name)s, %(surname)s,
            %(company_name)s, %(gender)s, %(id_type)s, %(id_number)s, %(company_number)s,
            %(date_of_birth)s, %(home_address)s, %(postal_address)s, %(country)s,
            %(email)s, %(mobile_phone)s, %(account_type)s, %(account_ownership)s,
            %(account_number)s, %(product_name)s, %(account_status)s, %(account_branch)s,
            %(account_currency)s, %(account_balance)s
        )
        """
        
        for customer in sample_customers:
            cursor.execute(insert_sql, customer)
        
        connection.commit()
        print(f"✅ Created {len(sample_customers)} sample customer records!")
        
        # Verify the data
        print("\n📊 Sample customer data:")
        cursor.execute("""
            SELECT 
                customer_type,
                COALESCE(CONCAT(first_name, ' ', surname), company_name) as name,
                account_number,
                account_type,
                account_balance,
                account_currency
            FROM customers
        """)
        
        customers = cursor.fetchall()
        print(f"{'Type':<12} {'Name':<25} {'Account Number':<18} {'Account Type':<15} {'Balance':<15} {'Currency':<8}")
        print("-" * 100)
        for customer in customers:
            type_, name, acc_num, acc_type, balance, currency = customer
            print(f"{type_:<12} {name:<25} {acc_num:<18} {acc_type:<15} {balance:<15} {currency:<8}")
        
        print(f"\n🎉 Database setup completed successfully!")
        print(f"📍 Database: {DB_CONFIG['database']}")
        print(f"📍 Table: customers")
        print(f"📍 Records: {len(customers)}")
        
    except Error as e:
        print(f"❌ Database error: {e}")
        if connection:
            connection.rollback()
        sys.exit(1)
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
            print("🔒 Database connection closed.")

if __name__ == "__main__":
    print("🚀 Creating normalized customers table for Amantin Financial Services...")
    print("=" * 70)
    create_customers_table()
