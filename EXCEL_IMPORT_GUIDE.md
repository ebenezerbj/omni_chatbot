# Excel Data Import Guide for Amantin Financial Services

## 📊 Overview

This guide helps you import customer and account data from Excel files into the Amantin Financial Services database while maintaining proper relationships between customers and accounts.

## 🚀 Quick Start

### 1. Generate Sample Excel Templates
```bash
python import_excel_data.py
# Choose option 4 to generate sample Excel files
```

### 2. Prepare Your Data
Use the generated sample files as templates:
- `sample_customers.xlsx` - Customer data template
- `sample_accounts.xlsx` - Account data template

### 3. Run Import
```bash
python import_excel_data.py
# Choose option 3 to import both customers and accounts
```

## 📋 Excel File Structure

### Customers Excel File

**Required Columns:**
- `first_name` - Customer's first name
- `surname` - Customer's surname  
- `email` - Email address (must be unique)

**Optional Columns:**
- `customer_id` - Existing customer ID (for linking)
- `phone_number` - Phone number (Ghana format)
- `date_of_birth` - Format: YYYY-MM-DD
- `gender` - male/female/other
- `address` - Physical address
- `city` - City name
- `region` - Ghana region
- `postal_code` - Postal code
- `id_type` - national_id/passport/drivers_license/voter_id/other
- `id_number` - ID number
- `occupation` - Job title
- `employer` - Company name
- `monthly_income` - Income in Ghana Cedis

**Example:**
```
first_name | surname | email              | phone_number | date_of_birth | gender | city  | monthly_income
John       | Smith   | john@example.com   | 0244123456   | 1985-06-15    | male   | Accra | 5000
Mary       | Asante  | mary@example.com   | 0551234567   | 1990-03-22    | female | Kumasi| 2500
```

### Accounts Excel File

**Required Columns:**
- `title` - Account name/title
- `category` - Account type (savings/current/business/loan/etc.)
- `customer_name` OR `customer_id` - Link to customer

**Optional Columns:**
- `account_id` - Existing account ID
- `account_number` - Account number (auto-generated if missing)
- `account_officer` - Assigned officer name
- `alt_acct_id` - Alternative account ID
- `online_actual_bal` OR `balance` - Account balance
- `inactiv_marker` OR `status` - active/inactive/dormant/suspended/closed
- `co_code` - Company/branch code (defaults to 001)
- `sms_subscribe` - true/false for SMS notifications
- `currency_code` - Currency (defaults to GHS)

**Example:**
```
title                | category | customer_name | account_officer | online_actual_bal | status
John Personal Savings| savings  | John Smith    | Sarah Mensah    | 15000.50         | active
Mary Salary Account  | current  | Mary Asante   | Francis Opoku   | 8500.25          | active
```

## 🔗 Customer-Account Linking

The import script links accounts to customers using:

1. **customer_id** - If you have existing customer IDs
2. **customer_name** - Full name matching (first_name + surname)

**Important:** Import customers BEFORE accounts to ensure proper linking.

## 🛡️ Data Validation & Cleaning

The script automatically:

### Phone Numbers
- Converts to Ghana format (+233...)
- Removes spaces, dashes, brackets
- Adds country code if missing

### Email Addresses
- Converts to lowercase
- Validates @ symbol presence
- Limits to 320 characters

### Currency Amounts
- Removes currency symbols (GHS, ₵)
- Removes commas from numbers
- Converts to decimal format
- Defaults to 0.00 for invalid values

### Account Types
- Validates against allowed categories:
  - savings, current, fixed_deposit, loan
  - credit_card, investment, business, joint
  - trust, pension, foreign_currency
  - mortgage, overdraft, term_deposit

## 📊 Import Process

### Step-by-Step Process

1. **Database Connection** - Connects to MySQL database
2. **File Validation** - Checks if Excel files exist and are readable
3. **Data Cleaning** - Cleans and validates all data
4. **Customer Import** - Imports customers with UUID generation
5. **Account Import** - Imports accounts and links to customers
6. **Relationship Mapping** - Maintains customer-account relationships
7. **Transaction Safety** - Uses database transactions for data integrity

### Generated Data

**For Each Customer:**
- UUID primary key (`id`)
- Unique customer number (`AMC00000001`, `AMC00000002`, etc.)
- Cleaned and validated data
- Ghana-specific formatting

**For Each Account:**
- UUID primary key (`id`)
- Unique account number (`AMT1000000001`, `AMT2000000001`, etc.)
- Foreign key links to customer
- Ghana Cedis currency default
- Current timestamp for creation

## 🚨 Error Handling

### Common Issues & Solutions

**"Customer not found for account"**
- Ensure customers are imported before accounts
- Check customer_name spelling matches exactly
- Verify customer_id exists in customer data

**"Invalid Excel file"**
- Check file path is correct
- Ensure Excel file is not corrupted
- Try saving as .xlsx format

**"Database connection failed"**
- Verify database is running (Laragon MySQL)
- Check config/config.py settings
- Ensure database `omni_chatbot` exists

**"Phone number formatting issues"**
- Use Ghana phone number format (0244123456)
- Remove spaces and special characters
- Script will auto-convert to +233 format

## 📈 Import Statistics

The script provides:
- Real-time progress updates
- Success/failure counts
- Detailed error logging
- Transaction rollback on failures

### Log Files
- `excel_import.log` - Detailed import log
- Console output for real-time feedback

## 🔄 Re-importing Data

### Handling Duplicates
- Customers: Email addresses must be unique
- Accounts: Account numbers must be unique
- Script will fail on duplicate entries

### Best Practices
1. **Test with small files first** (5-10 records)
2. **Backup database** before large imports
3. **Clean your Excel data** before import
4. **Import customers first**, then accounts
5. **Check logs** for any errors or warnings

## 💡 Tips for Success

### Excel Preparation
- Use consistent naming (exact spelling for customer names)
- Remove empty rows and columns
- Use standard date format (YYYY-MM-DD)
- Keep phone numbers in text format to preserve leading zeros
- Remove special characters from currency amounts

### Data Quality
- Verify customer names match exactly between files
- Ensure email addresses are unique
- Use valid Ghana phone number formats
- Check account categories are from allowed list

### Performance
- Import in batches for large datasets (1000 records at a time)
- Monitor system resources during import
- Use SSD storage for better performance

## 🆘 Support

If you encounter issues:

1. **Check the log file** `excel_import.log` for detailed errors
2. **Verify Excel file structure** matches the templates
3. **Test with sample data** first
4. **Check database connectivity** and permissions
5. **Review customer-account linking** logic

## 📞 Example Usage Commands

```bash
# Generate sample templates
python import_excel_data.py
# Select option 4

# Import customers only
python import_excel_data.py
# Select option 1
# Enter file path: customers.xlsx

# Import accounts only (after customers)
python import_excel_data.py  
# Select option 2
# Enter file path: accounts.xlsx

# Import both in sequence
python import_excel_data.py
# Select option 3
# Enter customers file: customers.xlsx
# Enter accounts file: accounts.xlsx
```

## ✅ Success Indicators

You'll know the import was successful when you see:
- "✅ Customer import completed: X successful, 0 failed"
- "✅ Account import completed: X successful, 0 failed"
- No error messages in the log
- Data visible in the database tables

---

**🏦 Amantin Financial Services - Data Import Complete!**
