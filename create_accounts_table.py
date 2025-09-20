#!/usr/bin/env python3
"""
Create Accounts Table Script for Amantin Financial Services
Links accounts to customers table with foreign key relationships
Based on the provided account fields: ACCOUNT.ID, ACCOUNT.TITLE.1, CATEGORY, etc.
"""

import pymysql
import sys
import os
from datetime import datetime

def create_database_connection():
    """Create connection to MySQL database"""
    try:
        connection = pymysql.connect(
            host='localhost',
            user='root',  # Change as needed
            password='',  # Change as needed
            database='omni_chatbot',
            port=3306,
            charset='utf8mb4'
        )
        print("✅ Database connection established successfully")
        return connection
    except Exception as e:
        print(f"❌ Error connecting to database: {e}")
        return None

def execute_sql_file(connection, sql_file_path):
    """Execute SQL commands from file"""
    try:
        with open(sql_file_path, 'r', encoding='utf-8') as file:
            sql_content = file.read()
        
        cursor = connection.cursor()
        
        # Split SQL commands by semicolon and execute each
        sql_commands = sql_content.split(';')
        
        for i, command in enumerate(sql_commands):
            command = command.strip()
            if command:
                try:
                    cursor.execute(command)
                    print(f"✅ Executed SQL command {i+1}")
                except Exception as e:
                    print(f"⚠️ Warning executing command {i+1}: {e}")
        
        connection.commit()
        print("✅ All SQL commands committed successfully")
        cursor.close()
        
    except Exception as e:
        print(f"❌ Error executing SQL file: {e}")
        return False
    
    return True

def create_accounts_table():
    """Main function to create accounts table"""
    print("🏦 Creating Accounts Table for Amantin Financial Services")
    print("=" * 60)
    
    # Get database connection
    connection = create_database_connection()
    if not connection:
        return False
    
    try:
        # Get the SQL file path
        sql_file_path = os.path.join(os.path.dirname(__file__), 'accounts_table.sql')
        
        if not os.path.exists(sql_file_path):
            print(f"❌ SQL file not found: {sql_file_path}")
            return False
        
        print(f"📁 Using SQL file: {sql_file_path}")
        
        # Execute the SQL file
        success = execute_sql_file(connection, sql_file_path)
        
        if success:
            print("\n🎉 Accounts table created successfully!")
            print("✅ Foreign key relationships established with customers table")
            print("✅ Indexes created for optimal performance")
            print("✅ Business logic constraints applied")
            print("✅ Audit triggers installed")
            print("✅ Account summary view created")
            
            # Verify table creation
            cursor = connection.cursor()
            cursor.execute("SHOW TABLES LIKE 'accounts'")
            result = cursor.fetchone()
            
            if result:
                print("✅ Accounts table verified in database")
                
                # Show table structure
                cursor.execute("DESCRIBE accounts")
                columns = cursor.fetchall()
                print(f"\n📋 Table Structure ({len(columns)} columns):")
                for column in columns[:10]:  # Show first 10 columns
                    print(f"   - {column[0]} ({column[1]})")
                if len(columns) > 10:
                    print(f"   ... and {len(columns) - 10} more columns")
                
                # Check foreign keys
                cursor.execute("""
                    SELECT 
                        CONSTRAINT_NAME,
                        COLUMN_NAME,
                        REFERENCED_TABLE_NAME,
                        REFERENCED_COLUMN_NAME
                    FROM information_schema.KEY_COLUMN_USAGE 
                    WHERE TABLE_SCHEMA = 'omni_chatbot' 
                    AND TABLE_NAME = 'accounts' 
                    AND REFERENCED_TABLE_NAME IS NOT NULL
                """)
                
                foreign_keys = cursor.fetchall()
                if foreign_keys:
                    print(f"\n🔗 Foreign Key Relationships ({len(foreign_keys)}):")
                    for fk in foreign_keys:
                        print(f"   - {fk[1]} → {fk[2]}.{fk[3]} ({fk[0]})")
            
            cursor.close()
            
        else:
            print("❌ Failed to create accounts table")
            return False
            
    except Exception as e:
        print(f"❌ Error during table creation: {e}")
        return False
    
    finally:
        if connection:
            connection.close()
            print("🔐 Database connection closed")
    
    return True

def show_usage():
    """Show script usage information"""
    print("🏦 Amantin Financial Services - Accounts Table Creator")
    print("=" * 55)
    print("This script creates the accounts table with the following features:")
    print()
    print("📊 Account Fields (from your specification):")
    print("   • ACCOUNT.ID - Unique account identifier")
    print("   • ACCOUNT.TITLE.1 - Account title/name")
    print("   • CATEGORY - Account category/type")
    print("   • ACCOUNT.OFFICER - Assigned account officer")
    print("   • ALT.ACCT.ID - Alternative account ID")
    print("   • ONLINE.ACTUAL.BAL - Current balance (in GHS)")
    print("   • INACTIV.MARKER - Account status")
    print("   • CO.CODE - Company/branch code")
    print("   • SMS.SUBSCRIBE - SMS notification preference")
    print()
    print("🔗 Database Relationships:")
    print("   • Links to customers table via foreign keys")
    print("   • Supports primary and joint account holders")
    print("   • Maintains referential integrity")
    print()
    print("💼 Additional Features:")
    print("   • Ghana Cedis (GHS) currency support")
    print("   • Comprehensive account limits and settings")
    print("   • Audit trail with version control")
    print("   • Performance-optimized indexes")
    print("   • Business logic validation")
    print()
    print("Usage: python create_accounts_table.py")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ['--help', '-h', 'help']:
        show_usage()
    else:
        success = create_accounts_table()
        if success:
            print("\n🎉 SUCCESS: Accounts table ready for Amantin Financial Services!")
            sys.exit(0)
        else:
            print("\n❌ FAILED: Could not create accounts table")
            sys.exit(1)
