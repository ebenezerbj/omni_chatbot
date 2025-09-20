"""
Excel Data Import Script for Amantin Financial Services
Imports customer and accounts data from Excel files into the database
Maintains proper foreign key relationships between customers and accounts
"""

import pandas as pd
import pymysql
import uuid
from datetime import datetime, date
import sys
import os
from typing import Dict, List, Optional, Tuple
import logging

# Add the project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.config import Config

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('excel_import.log', encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

class ExcelDataImporter:
    def __init__(self):
        """Initialize the Excel data importer with database connection."""
        self.connection = None
        self.customer_mapping = {}  # Maps old customer IDs to new UUIDs
        self.account_mapping = {}   # Maps old account IDs to new UUIDs
        
    def connect_database(self) -> bool:
        """Establish database connection."""
        try:
            self.connection = pymysql.connect(
                host=Config.MYSQL_HOST,
                port=Config.MYSQL_PORT,
                user=Config.MYSQL_USER,
                password=Config.MYSQL_PASSWORD,
                database=Config.MYSQL_DATABASE,
                charset='utf8mb4',
                autocommit=False  # Use transactions
            )
            logger.info("Database connection established")
            return True
        except Exception as e:
            logger.error(f"Database connection failed: {e}")
            return False
    
    def close_connection(self):
        """Close database connection."""
        if self.connection:
            self.connection.close()
            logger.info("Database connection closed")
    
    def validate_excel_file(self, file_path: str) -> bool:
        """Validate that the Excel file exists and is readable."""
        if not os.path.exists(file_path):
            logger.error(f"File not found: {file_path}")
            return False
        
        try:
            # Try to read the file to check if it's valid
            pd.read_excel(file_path, nrows=1)
            logger.info(f"Excel file validated: {file_path}")
            return True
        except Exception as e:
            logger.error(f"Invalid Excel file {file_path}: {e}")
            return False
    
    def clean_phone_number(self, phone: str) -> Optional[str]:
        """Clean and format phone number."""
        if pd.isna(phone) or not phone:
            return None
        
        # Convert to string and remove spaces/dashes
        phone = str(phone).replace(' ', '').replace('-', '').replace('(', '').replace(')', '')
        
        # Ghana phone number formatting
        if phone.startswith('0'):
            phone = '+233' + phone[1:]
        elif not phone.startswith('+'):
            phone = '+233' + phone
            
        return phone[:15]  # Limit length
    
    def clean_email(self, email: str) -> Optional[str]:
        """Clean and validate email address."""
        if pd.isna(email) or not email:
            return None
        
        email = str(email).strip().lower()
        if '@' not in email:
            return None
            
        return email[:320]  # Database limit
    
    def clean_currency_amount(self, amount) -> float:
        """Clean and convert currency amounts."""
        if pd.isna(amount) or amount == '':
            return 0.00
        
        # Handle string amounts with currency symbols
        if isinstance(amount, str):
            amount = amount.replace('GHS', '').replace('₵', '').replace(',', '').strip()
            
        try:
            return float(amount)
        except (ValueError, TypeError):
            return 0.00
    
    def generate_customer_number(self, index: int) -> str:
        """Generate unique customer number - using account_number field."""
        return f"AMC{str(index).zfill(8)}"
    
    def generate_account_number(self, index: int) -> str:
        """Generate unique account number."""
        return f"AMT{str(index).zfill(10)}"
    
    def import_customers(self, excel_file: str, sheet_name: str = 'Customers') -> bool:
        """
        Import customers from Excel file.
        
        Expected columns in Excel:
        - customer_id (optional - for existing systems)
        - first_name
        - surname  
        - email
        - phone_number
        - date_of_birth
        - gender
        - address
        - city
        - region
        - postal_code
        - id_type
        - id_number
        - occupation
        - employer
        - monthly_income
        """
        try:
            logger.info(f"Reading customers from {excel_file}, sheet: {sheet_name}")
            
            # Read Excel file
            df = pd.read_excel(excel_file, sheet_name=sheet_name)
            logger.info(f"Found {len(df)} customer records")
            
            # Print available columns for debugging
            logger.info(f"Available columns: {list(df.columns)}")
            
            successful_imports = 0
            failed_imports = 0
            
            with self.connection.cursor() as cursor:
                for index, row in df.iterrows():
                    try:
                        # Generate UUID for customer
                        customer_uuid = str(uuid.uuid4())
                        customer_number = self.generate_customer_number(index + 1)
                        
                        # Clean and validate data
                        first_name = str(row.get('first_name', '')).strip()[:100] if not pd.isna(row.get('first_name')) else None
                        surname = str(row.get('surname', '')).strip()[:100] if not pd.isna(row.get('surname')) else None
                        email = self.clean_email(row.get('email'))
                        phone = self.clean_phone_number(row.get('phone_number'))
                        
                        # Handle date of birth
                        dob = None
                        if not pd.isna(row.get('date_of_birth')):
                            if isinstance(row.get('date_of_birth'), datetime):
                                dob = row.get('date_of_birth').date()
                            elif isinstance(row.get('date_of_birth'), str):
                                try:
                                    dob = datetime.strptime(row.get('date_of_birth'), '%Y-%m-%d').date()
                                except:
                                    pass
                        
                        # Other fields
                        gender = str(row.get('gender', 'other')).lower()[:10] if not pd.isna(row.get('gender')) else 'other'
                        address = str(row.get('address', ''))[:500] if not pd.isna(row.get('address')) else None
                        city = str(row.get('city', ''))[:100] if not pd.isna(row.get('city')) else None
                        region = str(row.get('region', ''))[:100] if not pd.isna(row.get('region')) else None
                        postal_code = str(row.get('postal_code', ''))[:20] if not pd.isna(row.get('postal_code')) else None
                        id_type = str(row.get('id_type', 'other'))[:20] if not pd.isna(row.get('id_type')) else 'other'
                        id_number = str(row.get('id_number', ''))[:50] if not pd.isna(row.get('id_number')) else None
                        occupation = str(row.get('occupation', ''))[:100] if not pd.isna(row.get('occupation')) else None
                        employer = str(row.get('employer', ''))[:200] if not pd.isna(row.get('employer')) else None
                        monthly_income = self.clean_currency_amount(row.get('monthly_income'))
                        
                        # Insert customer
                        insert_query = """
                        INSERT INTO customers (
                            id, customer_type, first_name, middle_name, surname, gender,
                            id_type, id_number, date_of_birth, home_address, country,
                            email, mobile_phone, account_type, account_ownership, account_number,
                            product_name, account_branch, account_currency, account_balance,
                            created_at, updated_at
                        ) VALUES (
                            %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
                        )
                        """
                        
                        cursor.execute(insert_query, (
                            customer_uuid, 'individual', first_name, None, surname, gender,
                            id_type, id_number or customer_number, dob, address, 'Ghana',
                            email, phone, 'savings', 'single', customer_number,
                            'Personal Banking', city or 'Accra', 'GHS', monthly_income,
                            datetime.now(), datetime.now()
                        ))
                        
                        # Map old customer ID to new UUID (if provided)
                        old_customer_id = row.get('customer_id')
                        if not pd.isna(old_customer_id):
                            self.customer_mapping[str(old_customer_id)] = customer_uuid
                        
                        # Also map by name for account linking
                        full_name = f"{first_name} {surname}".strip()
                        self.customer_mapping[full_name] = customer_uuid
                        
                        successful_imports += 1
                        
                        if successful_imports % 100 == 0:
                            logger.info(f"Imported {successful_imports} customers...")
                            
                    except Exception as e:
                        failed_imports += 1
                        logger.error(f"Failed to import customer at row {index + 2}: {e}")
                        continue
                
                # Commit transaction
                self.connection.commit()
                logger.info(f"Customer import completed: {successful_imports} successful, {failed_imports} failed")
                return True
                
        except Exception as e:
            logger.error(f"Customer import failed: {e}")
            if self.connection:
                self.connection.rollback()
            return False
    
    def import_accounts(self, excel_file: str, sheet_name: str = 'Accounts') -> bool:
        """
        Import accounts from Excel file.
        
        Expected columns in Excel:
        - account_id (optional - for existing systems)
        - account_number (optional - will generate if missing)
        - title (account name)
        - category (account type)
        - customer_name (to link to customer)
        - customer_id (alternative to customer_name)
        - account_officer
        - alt_acct_id
        - online_actual_bal (or balance)
        - inactiv_marker (or status)
        - co_code
        - sms_subscribe
        - currency_code (defaults to GHS)
        """
        try:
            logger.info(f"Reading accounts from {excel_file}, sheet: {sheet_name}")
            
            # Read Excel file
            df = pd.read_excel(excel_file, sheet_name=sheet_name)
            logger.info(f"Found {len(df)} account records")
            
            # Print available columns for debugging
            logger.info(f"Available columns: {list(df.columns)}")
            
            successful_imports = 0
            failed_imports = 0
            
            with self.connection.cursor() as cursor:
                for index, row in df.iterrows():
                    try:
                        # Generate UUID for account
                        account_uuid = str(uuid.uuid4())
                        account_number = str(row.get('account_number', '')).strip() if not pd.isna(row.get('account_number')) else self.generate_account_number(index + 1)
                        
                        # Basic account info
                        title = str(row.get('title', 'Account'))[:200] if not pd.isna(row.get('title')) else 'Account'
                        category = str(row.get('category', 'savings')).lower()[:20] if not pd.isna(row.get('category')) else 'savings'
                        
                        # Find customer ID
                        customer_id = None
                        
                        # Try by customer_id first
                        if not pd.isna(row.get('customer_id')):
                            old_customer_id = str(row.get('customer_id'))
                            customer_id = self.customer_mapping.get(old_customer_id)
                        
                        # Try by customer_name if customer_id didn't work
                        if not customer_id and not pd.isna(row.get('customer_name')):
                            customer_name = str(row.get('customer_name')).strip()
                            customer_id = self.customer_mapping.get(customer_name)
                        
                        if not customer_id:
                            logger.warning(f"Could not find customer for account at row {index + 2}")
                            failed_imports += 1
                            continue
                        
                        # Account details
                        account_officer = str(row.get('account_officer', ''))[:100] if not pd.isna(row.get('account_officer')) else None
                        alt_acct_id = str(row.get('alt_acct_id', ''))[:50] if not pd.isna(row.get('alt_acct_id')) else None
                        
                        # Balance - try multiple column names
                        balance = self.clean_currency_amount(
                            row.get('online_actual_bal') or row.get('balance') or row.get('amount') or 0
                        )
                        
                        # Status
                        status = str(row.get('inactiv_marker', '') or row.get('status', 'active')).lower()
                        if status not in ['active', 'inactive', 'dormant', 'suspended', 'closed']:
                            status = 'active'
                        
                        co_code = str(row.get('co_code', '001'))[:10] if not pd.isna(row.get('co_code')) else '001'
                        sms_subscribe = bool(row.get('sms_subscribe', True)) if not pd.isna(row.get('sms_subscribe')) else True
                        currency_code = str(row.get('currency_code', 'GHS'))[:3] if not pd.isna(row.get('currency_code')) else 'GHS'
                        
                        # Insert account
                        insert_query = """
                        INSERT INTO accounts (
                            id, account_number, title, category, customer_id, primary_holder_id,
                            account_officer, alt_acct_id, online_actual_bal, available_balance,
                            inactiv_marker, co_code, sms_subscribe, currency_code,
                            account_opening_date, created_at, updated_at
                        ) VALUES (
                            %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
                        )
                        """
                        
                        cursor.execute(insert_query, (
                            account_uuid, account_number, title, category, customer_id, customer_id,
                            account_officer, alt_acct_id, balance, balance,
                            status, co_code, sms_subscribe, currency_code,
                            date.today(), datetime.now(), datetime.now()
                        ))
                        
                        # Map old account ID to new UUID
                        old_account_id = row.get('account_id')
                        if not pd.isna(old_account_id):
                            self.account_mapping[str(old_account_id)] = account_uuid
                        
                        successful_imports += 1
                        
                        if successful_imports % 100 == 0:
                            logger.info(f"Imported {successful_imports} accounts...")
                            
                    except Exception as e:
                        failed_imports += 1
                        logger.error(f"Failed to import account at row {index + 2}: {e}")
                        continue
                
                # Commit transaction
                self.connection.commit()
                logger.info(f"Account import completed: {successful_imports} successful, {failed_imports} failed")
                return True
                
        except Exception as e:
            logger.error(f"Account import failed: {e}")
            if self.connection:
                self.connection.rollback()
            return False
    
    def generate_sample_excel(self, output_dir: str = "."):
        """Generate sample Excel files with proper structure."""
        try:
            # Sample customer data
            customers_data = {
                'customer_id': ['CUST001', 'CUST002', 'CUST003'],
                'first_name': ['John', 'Mary', 'Kwame'],
                'surname': ['Smith', 'Asante', 'Osei'],
                'email': ['john.smith@example.com', 'mary.asante@example.com', 'kwame.osei@example.com'],
                'phone_number': ['0244123456', '0551234567', '0201234567'],
                'date_of_birth': ['1985-06-15', '1990-03-22', '1982-11-08'],
                'gender': ['male', 'female', 'male'],
                'address': ['123 Independence Avenue', '456 Liberation Road', '789 Castle Road'],
                'city': ['Accra', 'Kumasi', 'Takoradi'],
                'region': ['Greater Accra', 'Ashanti', 'Western'],
                'postal_code': ['GA-123-4567', 'AK-456-7890', 'WR-789-0123'],
                'id_type': ['national_id', 'passport', 'drivers_license'],
                'id_number': ['GHA-123456789-1', 'G1234567', 'DL123456'],
                'occupation': ['Software Engineer', 'Teacher', 'Business Owner'],
                'employer': ['Tech Corp', 'Ghana Education Service', 'Self Employed'],
                'monthly_income': [5000, 2500, 8000]
            }
            
            # Sample account data
            accounts_data = {
                'account_id': ['ACC001', 'ACC002', 'ACC003', 'ACC004'],
                'account_number': ['AMT1000000001', 'AMT2000000001', 'AMT3000000001', 'AMT4000000001'],
                'title': ['John Personal Savings', 'Mary Salary Account', 'Kwame Business Current', 'John Investment Account'],
                'category': ['savings', 'current', 'business', 'investment'],
                'customer_name': ['John Smith', 'Mary Asante', 'Kwame Osei', 'John Smith'],
                'customer_id': ['CUST001', 'CUST002', 'CUST003', 'CUST001'],
                'account_officer': ['Sarah Mensah', 'Francis Opoku', 'Grace Adjei', 'Sarah Mensah'],
                'alt_acct_id': ['ALT001', 'ALT002', 'ALT003', 'ALT004'],
                'online_actual_bal': [15000.50, 8500.25, 125000.00, 50000.00],
                'inactiv_marker': ['active', 'active', 'active', 'active'],
                'co_code': ['001', '002', '003', '001'],
                'sms_subscribe': [True, True, False, True],
                'currency_code': ['GHS', 'GHS', 'GHS', 'GHS']
            }
            
            # Create DataFrames
            customers_df = pd.DataFrame(customers_data)
            accounts_df = pd.DataFrame(accounts_data)
            
            # Write to Excel files
            customers_file = os.path.join(output_dir, 'sample_customers.xlsx')
            accounts_file = os.path.join(output_dir, 'sample_accounts.xlsx')
            
            customers_df.to_excel(customers_file, sheet_name='Customers', index=False)
            accounts_df.to_excel(accounts_file, sheet_name='Accounts', index=False)
            
            logger.info(f"Sample Excel files generated:")
            logger.info(f"   - {customers_file}")
            logger.info(f"   - {accounts_file}")
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to generate sample Excel files: {e}")
            return False

def main():
    """Main function to run the import process."""
    print("AMANTIN FINANCIAL SERVICES - EXCEL DATA IMPORTER")
    print("=" * 60)
    
    importer = ExcelDataImporter()
    
    if not importer.connect_database():
        print("Cannot connect to database. Please check your configuration.")
        return
    
    try:
        # Show menu
        while True:
            print("\nIMPORT OPTIONS:")
            print("1. Import Customers from Excel")
            print("2. Import Accounts from Excel")
            print("3. Import Both (Customers first, then Accounts)")
            print("4. Generate Sample Excel Files")
            print("5. Exit")
            
            choice = input("\nSelect option (1-5): ").strip()
            
            if choice == '1':
                file_path = input("Enter path to customers Excel file: ").strip()
                sheet_name = input("Enter sheet name (default: Customers): ").strip() or 'Customers'
                
                if importer.validate_excel_file(file_path):
                    importer.import_customers(file_path, sheet_name)
                    
            elif choice == '2':
                file_path = input("Enter path to accounts Excel file: ").strip()
                sheet_name = input("Enter sheet name (default: Accounts): ").strip() or 'Accounts'
                
                if importer.validate_excel_file(file_path):
                    importer.import_accounts(file_path, sheet_name)
                    
            elif choice == '3':
                customers_file = input("Enter path to customers Excel file: ").strip()
                accounts_file = input("Enter path to accounts Excel file: ").strip()
                
                if importer.validate_excel_file(customers_file) and importer.validate_excel_file(accounts_file):
                    print("\nImporting customers first...")
                    if importer.import_customers(customers_file):
                        print("\nNow importing accounts...")
                        importer.import_accounts(accounts_file)
                    else:
                        print("Customer import failed. Skipping account import.")
                        
            elif choice == '4':
                output_dir = input("Enter output directory (default: current): ").strip() or "."
                importer.generate_sample_excel(output_dir)
                
            elif choice == '5':
                break
                
            else:
                print("Invalid choice. Please select 1-5.")
    
    finally:
        importer.close_connection()
        print("\nImport process completed. Check excel_import.log for details.")

if __name__ == "__main__":
    main()
