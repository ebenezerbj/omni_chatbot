#!/usr/bin/env python3
"""
Update existing customer records to use Ghana Cedis (GHS) instead of USD
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pymysql
from config.config import Config

def update_currency_to_ghs():
    """Update all existing customer records to use GHS currency"""
    try:
        # Connect directly to MySQL
        connection = pymysql.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE,
            port=Config.MYSQL_PORT,
            charset='utf8mb4',
            autocommit=True
        )
        
        # Update existing customers to use GHS currency
        update_sql = """
        UPDATE customers 
        SET account_currency = 'GHS' 
        WHERE account_currency = 'USD' OR account_currency IS NULL
        """
        
        cursor = connection.cursor()
        
        # Execute the update
        cursor.execute(update_sql)
        updated_rows = cursor.rowcount
        
        cursor.close()
        connection.close()
        
        print(f"Successfully updated {updated_rows} customer records to use GHS currency")
        
    except Exception as e:
        print(f"Error updating currency: {e}")
        return False
    
    return True

if __name__ == "__main__":
    print("Updating customer currency to Ghana Cedis (GHS)...")
    if update_currency_to_ghs():
        print("Currency update completed successfully!")
    else:
        print("Currency update failed!")
