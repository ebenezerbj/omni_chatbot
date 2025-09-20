"""
Accounts Database Service Extension for Amantin Financial Services
Handles account operations and relationships with customers table
"""

from datetime import datetime, date
from decimal import Decimal
from typing import Dict, List, Optional, Union
import uuid
import logging

class AccountsService:
    """Service for managing accounts and their relationships to customers"""
    
    def __init__(self, db_service):
        """Initialize with existing database service"""
        self.db_service = db_service
        self.logger = logging.getLogger(__name__)
    
    def create_account(self, account_data: Dict) -> Optional[Dict]:
        """
        Create a new account linked to a customer
        
        Args:
            account_data: Dictionary containing account information
            Required fields: customer_id, title, category
            Optional fields: account_officer, alt_acct_id, online_actual_bal, etc.
        
        Returns:
            Dictionary with account information or None if failed
        """
        try:
            connection = self.db_service.get_connection()
            cursor = connection.cursor()
            
            # Generate account ID if not provided
            account_id = account_data.get('id', str(uuid.uuid4()))
            
            # Generate account number if not provided
            if not account_data.get('account_number'):
                cursor.execute("""
                    SELECT CONCAT('AMT', LPAD(FLOOR(RAND() * 999999999999), 12, '0')) as account_number
                """)
                result = cursor.fetchone()
                account_number = result[0] if result else f"AMT{str(uuid.uuid4()).replace('-', '')[:12]}"
            else:
                account_number = account_data['account_number']
            
            # Prepare account data with defaults
            insert_data = {
                'id': account_id,
                'customer_id': account_data['customer_id'],
                'primary_holder_id': account_data.get('primary_holder_id', account_data['customer_id']),
                'joint_holder_id': account_data.get('joint_holder_id'),
                'title': account_data['title'],
                'category': account_data['category'],
                'account_officer': account_data.get('account_officer'),
                'alt_acct_id': account_data.get('alt_acct_id'),
                'online_actual_bal': Decimal(str(account_data.get('online_actual_bal', '0.00'))),
                'available_balance': Decimal(str(account_data.get('available_balance', account_data.get('online_actual_bal', '0.00')))),
                'ledger_balance': Decimal(str(account_data.get('ledger_balance', account_data.get('online_actual_bal', '0.00')))),
                'inactiv_marker': account_data.get('inactiv_marker', 'active'),
                'co_code': account_data.get('co_code', '001'),
                'sms_subscribe': account_data.get('sms_subscribe', True),
                'email_subscribe': account_data.get('email_subscribe', True),
                'account_number': account_number,
                'currency_code': account_data.get('currency_code', 'GHS'),
                'daily_transaction_limit': Decimal(str(account_data.get('daily_transaction_limit', '10000.00'))),
                'monthly_transaction_limit': Decimal(str(account_data.get('monthly_transaction_limit', '100000.00'))),
                'account_opening_date': account_data.get('account_opening_date', date.today()),
                'created_by': account_data.get('created_by')
            }
            
            # Build INSERT query
            columns = ', '.join(insert_data.keys())
            placeholders = ', '.join(['%s'] * len(insert_data))
            
            query = f"""
                INSERT INTO accounts ({columns})
                VALUES ({placeholders})
            """
            
            cursor.execute(query, list(insert_data.values()))
            connection.commit()
            
            self.logger.info(f"Account created successfully: {account_id}")
            
            # Return the created account
            return self.get_account_by_id(account_id)
            
        except Exception as e:
            self.logger.error(f"Error creating account: {e}")
            if connection:
                connection.rollback()
            return None
        finally:
            if cursor:
                cursor.close()
    
    def get_account_by_id(self, account_id: str) -> Optional[Dict]:
        """Get account by ID with customer information"""
        try:
            connection = self.db_service.get_connection()
            cursor = connection.cursor()
            
            query = """
                SELECT 
                    a.*,
                    c.first_name, c.surname, c.email as customer_email,
                    c.mobile_phone, c.customer_type,
                    jc.first_name as joint_first_name, jc.surname as joint_surname
                FROM accounts a
                LEFT JOIN customers c ON a.primary_holder_id = c.id
                LEFT JOIN customers jc ON a.joint_holder_id = jc.id
                WHERE a.id = %s AND a.is_deleted = FALSE
            """
            
            cursor.execute(query, (account_id,))
            result = cursor.fetchone()
            
            if result:
                columns = [desc[0] for desc in cursor.description]
                account = dict(zip(columns, result))
                
                # Format monetary values
                for field in ['online_actual_bal', 'available_balance', 'ledger_balance']:
                    if account.get(field) is not None:
                        account[field] = float(account[field])
                
                # Format dates
                for field in ['account_opening_date', 'last_transaction_date', 'account_closure_date']:
                    if account.get(field):
                        account[field] = account[field].isoformat() if hasattr(account[field], 'isoformat') else str(account[field])
                
                return account
            
            return None
            
        except Exception as e:
            self.logger.error(f"Error getting account by ID: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def get_accounts_by_customer(self, customer_id: str) -> List[Dict]:
        """Get all accounts for a customer"""
        try:
            connection = self.db_service.get_connection()
            cursor = connection.cursor()
            
            query = """
                SELECT * FROM account_summary
                WHERE customer_id = %s OR joint_holder_id = %s
                ORDER BY account_opening_date DESC
            """
            
            cursor.execute(query, (customer_id, customer_id))
            results = cursor.fetchall()
            
            accounts = []
            if results:
                columns = [desc[0] for desc in cursor.description]
                for result in results:
                    account = dict(zip(columns, result))
                    
                    # Format monetary values
                    if account.get('online_actual_bal') is not None:
                        account['online_actual_bal'] = float(account['online_actual_bal'])
                    
                    accounts.append(account)
            
            return accounts
            
        except Exception as e:
            self.logger.error(f"Error getting accounts by customer: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def update_account_balance(self, account_id: str, new_balance: Union[str, Decimal], 
                             transaction_type: str = 'update') -> bool:
        """Update account balance and related fields"""
        try:
            connection = self.db_service.get_connection()
            cursor = connection.cursor()
            
            new_balance = Decimal(str(new_balance))
            
            query = """
                UPDATE accounts 
                SET 
                    online_actual_bal = %s,
                    available_balance = %s,
                    ledger_balance = %s,
                    last_transaction_date = %s,
                    updated_at = %s
                WHERE id = %s AND is_deleted = FALSE
            """
            
            now = datetime.now()
            cursor.execute(query, (
                new_balance, new_balance, new_balance, now, now, account_id
            ))
            
            if cursor.rowcount > 0:
                connection.commit()
                self.logger.info(f"Account balance updated: {account_id} = GHS {new_balance}")
                return True
            else:
                self.logger.warning(f"No account found to update: {account_id}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error updating account balance: {e}")
            if connection:
                connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()
    
    def search_accounts(self, search_params: Dict) -> List[Dict]:
        """Search accounts with various criteria"""
        try:
            connection = self.db_service.get_connection()
            cursor = connection.cursor()
            
            # Build dynamic WHERE clause
            where_conditions = ["a.is_deleted = FALSE"]
            params = []
            
            if search_params.get('account_number'):
                where_conditions.append("a.account_number LIKE %s")
                params.append(f"%{search_params['account_number']}%")
            
            if search_params.get('customer_name'):
                where_conditions.append("(CONCAT(c.first_name, ' ', c.surname) LIKE %s OR c.company_name LIKE %s)")
                params.extend([f"%{search_params['customer_name']}%", f"%{search_params['customer_name']}%"])
            
            if search_params.get('category'):
                where_conditions.append("a.category = %s")
                params.append(search_params['category'])
            
            if search_params.get('account_officer'):
                where_conditions.append("a.account_officer LIKE %s")
                params.append(f"%{search_params['account_officer']}%")
            
            if search_params.get('status'):
                where_conditions.append("a.inactiv_marker = %s")
                params.append(search_params['status'])
            
            if search_params.get('co_code'):
                where_conditions.append("a.co_code = %s")
                params.append(search_params['co_code'])
            
            where_clause = " AND ".join(where_conditions)
            
            query = f"""
                SELECT 
                    a.id, a.account_number, a.title, a.category, a.online_actual_bal,
                    a.inactiv_marker, a.account_officer, a.co_code, a.sms_subscribe,
                    CONCAT(c.first_name, ' ', c.surname) as customer_name,
                    c.email, c.mobile_phone, c.customer_type,
                    a.account_opening_date, a.last_transaction_date
                FROM accounts a
                LEFT JOIN customers c ON a.primary_holder_id = c.id
                WHERE {where_clause}
                ORDER BY a.created_at DESC
                LIMIT %s
            """
            
            limit = search_params.get('limit', 50)
            params.append(limit)
            
            cursor.execute(query, params)
            results = cursor.fetchall()
            
            accounts = []
            if results:
                columns = [desc[0] for desc in cursor.description]
                for result in results:
                    account = dict(zip(columns, result))
                    
                    # Format balance
                    if account.get('online_actual_bal') is not None:
                        account['online_actual_bal'] = float(account['online_actual_bal'])
                    
                    accounts.append(account)
            
            return accounts
            
        except Exception as e:
            self.logger.error(f"Error searching accounts: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def get_account_statistics(self) -> Dict:
        """Get account statistics for reporting"""
        try:
            connection = self.db_service.get_connection()
            cursor = connection.cursor()
            
            stats = {}
            
            # Total accounts by category
            cursor.execute("""
                SELECT category, COUNT(*) as count, SUM(online_actual_bal) as total_balance
                FROM accounts
                WHERE is_deleted = FALSE
                GROUP BY category
            """)
            
            category_stats = {}
            for row in cursor.fetchall():
                category_stats[row[0]] = {
                    'count': row[1],
                    'total_balance': float(row[2]) if row[2] else 0.0
                }
            stats['by_category'] = category_stats
            
            # Total accounts by status
            cursor.execute("""
                SELECT inactiv_marker, COUNT(*) as count
                FROM accounts
                WHERE is_deleted = FALSE
                GROUP BY inactiv_marker
            """)
            
            status_stats = {}
            for row in cursor.fetchall():
                status_stats[row[0]] = row[1]
            stats['by_status'] = status_stats
            
            # Overall totals
            cursor.execute("""
                SELECT 
                    COUNT(*) as total_accounts,
                    SUM(online_actual_bal) as total_balance,
                    AVG(online_actual_bal) as average_balance
                FROM accounts
                WHERE is_deleted = FALSE
            """)
            
            row = cursor.fetchone()
            stats['totals'] = {
                'total_accounts': row[0],
                'total_balance': float(row[1]) if row[1] else 0.0,
                'average_balance': float(row[2]) if row[2] else 0.0
            }
            
            return stats
            
        except Exception as e:
            self.logger.error(f"Error getting account statistics: {e}")
            return {}
        finally:
            if cursor:
                cursor.close()
