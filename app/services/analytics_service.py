"""
Advanced Analytics Service for Customer Data and Behavior Analysis
Provides comprehensive insights into customer interactions, preferences, and trends
"""

import pymysql
from pymysql import Error
import json
from datetime import datetime, timedelta
from collections import defaultdict, Counter
from flask import current_app
import pandas as pd
from typing import Dict, List, Any, Optional, Tuple

class AnalyticsService:
    """Service for advanced customer analytics and behavior analysis"""
    
    def __init__(self):
        from app.services.database_service import DatabaseService
        self.db_service = DatabaseService()
        # Establish connection immediately
        self.db_service.get_connection()
    
    def get_customer_demographics(self) -> Dict[str, Any]:
        """Analyze customer demographics"""
        try:
            cursor = self.db_service.connection.cursor(pymysql.cursors.DictCursor)
            
            # Customer type distribution
            cursor.execute("""
                SELECT customer_type, COUNT(*) as count 
                FROM customers 
                GROUP BY customer_type
            """)
            customer_types = {row['customer_type']: row['count'] for row in cursor.fetchall()}
            
            # Gender distribution (for individual customers)
            cursor.execute("""
                SELECT gender, COUNT(*) as count 
                FROM customers 
                WHERE customer_type = 'individual' AND gender IS NOT NULL
                GROUP BY gender
            """)
            gender_dist = {row['gender']: row['count'] for row in cursor.fetchall()}
            
            # Age distribution
            cursor.execute("""
                SELECT 
                    CASE 
                        WHEN TIMESTAMPDIFF(YEAR, date_of_birth, CURDATE()) < 25 THEN '18-24'
                        WHEN TIMESTAMPDIFF(YEAR, date_of_birth, CURDATE()) < 35 THEN '25-34'
                        WHEN TIMESTAMPDIFF(YEAR, date_of_birth, CURDATE()) < 45 THEN '35-44'
                        WHEN TIMESTAMPDIFF(YEAR, date_of_birth, CURDATE()) < 55 THEN '45-54'
                        WHEN TIMESTAMPDIFF(YEAR, date_of_birth, CURDATE()) < 65 THEN '55-64'
                        ELSE '65+'
                    END as age_group,
                    COUNT(*) as count
                FROM customers 
                WHERE date_of_birth IS NOT NULL
                GROUP BY age_group
                ORDER BY age_group
            """)
            age_groups = dict(cursor.fetchall())
            
            # Geographic distribution
            cursor.execute("""
                SELECT country, COUNT(*) as count 
                FROM customers 
                GROUP BY country 
                ORDER BY count DESC
            """)
            countries = dict(cursor.fetchall())
            
            cursor.close()
            
            return {
                'customer_types': customer_types,
                'gender_distribution': gender_dist,
                'age_groups': age_groups,
                'geographic_distribution': countries,
                'total_customers': sum(customer_types.values())
            }
            
        except Exception as e:
            current_app.logger.error(f"Error in customer demographics: {e}")
            return {}

    def get_account_analytics(self) -> Dict[str, Any]:
        """Analyze account-related metrics"""
        try:
            cursor = self.db_service.connection.cursor(pymysql.cursors.DictCursor)
            
            # Account type distribution
            cursor.execute("""
                SELECT category, COUNT(*) as count, SUM(online_actual_bal) as total_balance
                FROM accounts 
                WHERE category IS NOT NULL
                GROUP BY category
                ORDER BY count DESC
            """)
            account_types = []
            for row in cursor.fetchall():
                account_types.append({
                    'category': row['category'],
                    'count': row['count'],
                    'total_balance': float(row['total_balance']) if row['total_balance'] else 0
                })
            
            # Currency distribution
            cursor.execute("""
                SELECT currency_code, COUNT(*) as count, SUM(online_actual_bal) as total_balance
                FROM accounts 
                GROUP BY currency_code
                ORDER BY count DESC
            """)
            currencies = []
            for row in cursor.fetchall():
                currencies.append({
                    'currency': row['currency_code'],
                    'count': row['count'],
                    'total_balance': float(row['total_balance']) if row['total_balance'] else 0
                })
            
            # Balance distribution
            cursor.execute("""
                SELECT 
                    CASE 
                        WHEN online_actual_bal < 1000 THEN '< 1K'
                        WHEN online_actual_bal < 10000 THEN '1K - 10K'
                        WHEN online_actual_bal < 50000 THEN '10K - 50K'
                        WHEN online_actual_bal < 100000 THEN '50K - 100K'
                        WHEN online_actual_bal < 500000 THEN '100K - 500K'
                        ELSE '500K+'
                    END as balance_range,
                    COUNT(*) as count
                FROM accounts 
                WHERE online_actual_bal > 0
                GROUP BY balance_range
                ORDER BY MIN(online_actual_bal)
            """)
            balance_ranges = dict(cursor.fetchall())
            
            # Active vs Inactive accounts
            cursor.execute("""
                SELECT inactiv_marker, COUNT(*) as count
                FROM accounts 
                GROUP BY inactiv_marker
            """)
            activity_status = dict(cursor.fetchall())
            
            # SMS subscription analysis
            cursor.execute("""
                SELECT sms_subscribe, COUNT(*) as count
                FROM accounts 
                GROUP BY sms_subscribe
            """)
            sms_subscription = dict(cursor.fetchall())
            
            cursor.close()
            
            return {
                'account_types': account_types,
                'currencies': currencies,
                'balance_ranges': balance_ranges,
                'activity_status': activity_status,
                'sms_subscription': sms_subscription
            }
            
        except Exception as e:
            current_app.logger.error(f"Error in account analytics: {e}")
            return {}

    def get_conversation_analytics(self, days: int = 30) -> Dict[str, Any]:
        """Analyze chatbot conversation patterns"""
        try:
            cursor = self.db_service.connection.cursor(pymysql.cursors.DictCursor)
            start_date = datetime.now() - timedelta(days=days)
            
            # Daily conversation volume
            cursor.execute("""
                SELECT DATE(started_at) as date, COUNT(*) as count
                FROM conversations 
                WHERE started_at >= %s
                GROUP BY DATE(started_at)
                ORDER BY date
            """, (start_date,))
            daily_conversations = []
            for row in cursor.fetchall():
                daily_conversations.append({
                    'date': row['date'].strftime('%Y-%m-%d') if row['date'] else '',
                    'count': row['count']
                })
            
            # Conversation status distribution
            cursor.execute("""
                SELECT status, COUNT(*) as count
                FROM conversations 
                WHERE started_at >= %s
                GROUP BY status
            """, (start_date,))
            status_distribution = {row['status']: row['count'] for row in cursor.fetchall()}
            
            # Average conversation duration (in minutes)
            cursor.execute("""
                SELECT AVG(TIMESTAMPDIFF(MINUTE, started_at, ended_at)) as avg_duration
                FROM conversations 
                WHERE started_at >= %s AND ended_at IS NOT NULL
            """, (start_date,))
            result = cursor.fetchone()
            avg_duration = float(result['avg_duration']) if result['avg_duration'] else 0
            
            # Satisfaction scores distribution
            cursor.execute("""
                SELECT 
                    CASE 
                        WHEN satisfaction_score >= 4.5 THEN 'Excellent'
                        WHEN satisfaction_score >= 3.5 THEN 'Good'
                        WHEN satisfaction_score >= 2.5 THEN 'Fair'
                        WHEN satisfaction_score >= 1.5 THEN 'Poor'
                        ELSE 'Very Poor'
                    END as satisfaction_level,
                    COUNT(*) as count
                FROM conversations 
                WHERE started_at >= %s AND satisfaction_score IS NOT NULL
                GROUP BY 
                    CASE 
                        WHEN satisfaction_score >= 4.5 THEN 'Excellent'
                        WHEN satisfaction_score >= 3.5 THEN 'Good'
                        WHEN satisfaction_score >= 2.5 THEN 'Fair'
                        WHEN satisfaction_score >= 1.5 THEN 'Poor'
                        ELSE 'Very Poor'
                    END
                ORDER BY count DESC
            """, (start_date,))
            satisfaction_scores = {row['satisfaction_level']: row['count'] for row in cursor.fetchall()}
            
            # Average satisfaction score
            cursor.execute("""
                SELECT AVG(satisfaction_score) as avg_satisfaction
                FROM conversations 
                WHERE started_at >= %s AND satisfaction_score IS NOT NULL
            """, (start_date,))
            result = cursor.fetchone()
            avg_satisfaction = float(result['avg_satisfaction']) if result['avg_satisfaction'] else 0
            
            # Peak hours analysis
            cursor.execute("""
                SELECT HOUR(started_at) as hour, COUNT(*) as count
                FROM conversations 
                WHERE started_at >= %s
                GROUP BY HOUR(started_at)
                ORDER BY hour
            """, (start_date,))
            hourly_distribution = {row['hour']: row['count'] for row in cursor.fetchall()}
            
            # Total conversations in period
            total_conversations = sum([item['count'] for item in daily_conversations])
            
            cursor.close()
            
            return {
                'daily_conversations': daily_conversations,
                'total_conversations': total_conversations,
                'avg_conversations_per_day': total_conversations / days if days > 0 else 0,
                'status_distribution': status_distribution,
                'avg_duration_minutes': round(avg_duration, 2),
                'satisfaction_scores': satisfaction_scores,
                'avg_satisfaction': round(avg_satisfaction, 2),
                'hourly_distribution': hourly_distribution,
                'peak_hours': sorted(hourly_distribution.items(), key=lambda x: x[1], reverse=True)[:3]
            }
            
        except Exception as e:
            current_app.logger.error(f"Error in conversation analytics: {e}")
            return {'error': str(e)}

    def get_customer_behavior_insights(self) -> Dict[str, Any]:
        """Analyze customer behavior patterns"""
        try:
            cursor = self.db_service.connection.cursor(pymysql.cursors.DictCursor)
            
            # Customers with multiple accounts
            cursor.execute("""
                SELECT 
                    COUNT(CASE WHEN account_count = 1 THEN 1 END) as single_account,
                    COUNT(CASE WHEN account_count = 2 THEN 1 END) as two_accounts,
                    COUNT(CASE WHEN account_count = 3 THEN 1 END) as three_accounts,
                    COUNT(CASE WHEN account_count > 3 THEN 1 END) as multiple_accounts
                FROM (
                    SELECT c.id, COUNT(a.id) as account_count
                    FROM customers c
                    LEFT JOIN accounts a ON c.id = a.customer_id AND a.is_deleted = FALSE
                    GROUP BY c.id
                ) as customer_accounts
            """)
            result = cursor.fetchone()
            account_ownership = {
                'single_account': result['single_account'] or 0,
                'two_accounts': result['two_accounts'] or 0, 
                'three_accounts': result['three_accounts'] or 0,
                'multiple_accounts': result['multiple_accounts'] or 0
            }
            
            # High-value customers (simplified approach using ORDER BY and LIMIT)
            cursor.execute("""
                SELECT COUNT(*) as total_customers FROM customers
            """)
            total_customers = cursor.fetchone()['total_customers']
            
            # Get top 10% threshold
            top_10_percent = max(1, int(total_customers * 0.1))
            cursor.execute("""
                SELECT COUNT(*) as high_value_customers
                FROM (
                    SELECT c.id, SUM(a.online_actual_bal) as total_balance
                    FROM customers c
                    JOIN accounts a ON c.id = a.customer_id AND a.is_deleted = FALSE
                    GROUP BY c.id
                    ORDER BY total_balance DESC
                    LIMIT %s
                ) as high_value
            """, (top_10_percent,))
            high_value_count = cursor.fetchone()['high_value_customers'] or 0
            
            # Customer engagement levels (simplified - no conversations table yet)
            # Based on account activity instead
            cursor.execute("""
                SELECT 
                    COUNT(CASE WHEN account_count = 0 THEN 1 END) as inactive_customers,
                    COUNT(CASE WHEN account_count = 1 THEN 1 END) as low_engagement,
                    COUNT(CASE WHEN account_count BETWEEN 2 AND 3 THEN 1 END) as medium_engagement,
                    COUNT(CASE WHEN account_count > 3 THEN 1 END) as high_engagement
                FROM (
                    SELECT c.id, COUNT(a.id) as account_count
                    FROM customers c
                    LEFT JOIN accounts a ON c.id = a.customer_id AND a.is_deleted = FALSE AND a.inactiv_marker = 'active'
                    GROUP BY c.id
                ) as engagement_data
            """)
            engagement_result = cursor.fetchone()
            engagement_levels = {
                'inactive_customers': engagement_result['inactive_customers'] or 0,
                'low_engagement': engagement_result['low_engagement'] or 0,
                'medium_engagement': engagement_result['medium_engagement'] or 0, 
                'high_engagement': engagement_result['high_engagement'] or 0
            }
            
            cursor.close()
            
            return {
                'account_ownership_patterns': account_ownership,
                'high_value_customers': high_value_count,
                'engagement_levels': engagement_levels
            }
            
        except Exception as e:
            current_app.logger.error(f"Error in customer behavior insights: {e}")
            return {'error': str(e)}

    def get_financial_insights(self) -> Dict[str, Any]:
        """Analyze financial metrics and trends"""
        try:
            cursor = self.db_service.connection.cursor(pymysql.cursors.DictCursor)
            
            # Total assets under management
            cursor.execute("""
                SELECT 
                    SUM(online_actual_bal) as total_aum,
                    AVG(online_actual_bal) as avg_balance,
                    COUNT(*) as total_accounts
                FROM accounts 
                WHERE online_actual_bal > 0 AND is_deleted = FALSE
            """)
            aum_data = cursor.fetchone()
            total_aum = float(aum_data['total_aum']) if aum_data['total_aum'] else 0
            avg_balance = float(aum_data['avg_balance']) if aum_data['avg_balance'] else 0
            total_accounts = aum_data['total_accounts'] or 0
            
            # AUM by account category
            cursor.execute("""
                SELECT category, SUM(online_actual_bal) as category_aum
                FROM accounts 
                WHERE online_actual_bal > 0 AND category IS NOT NULL AND is_deleted = FALSE
                GROUP BY category
                ORDER BY category_aum DESC
            """)
            aum_data = cursor.fetchall()
            aum_by_category = []
            for row in aum_data:
                aum_by_category.append({
                    'category': row['category'],
                    'aum': float(row['category_aum']),
                    'percentage': round((float(row['category_aum']) / total_aum) * 100, 2) if total_aum > 0 else 0
                })
            
            # Monthly growth (based on account creation)
            cursor.execute("""
                SELECT 
                    DATE_FORMAT(created_at, '%%Y-%%m') as month,
                    COUNT(*) as new_accounts,
                    SUM(online_actual_bal) as new_balance
                FROM accounts 
                WHERE created_at >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH) AND is_deleted = FALSE
                GROUP BY DATE_FORMAT(created_at, '%%Y-%%m')
                ORDER BY month
            """)
            growth_data = cursor.fetchall()
            growth_trends = []
            for row in growth_data:
                growth_trends.append({
                    'month': row['month'],
                    'new_accounts': row['new_accounts'],
                    'new_balance': float(row['new_balance']) if row['new_balance'] else 0
                })
            
            cursor.close()
            
            return {
                'total_aum': total_aum,
                'average_balance': avg_balance,
                'total_accounts': total_accounts,
                'aum_by_category': aum_by_category,
                'growth_trends': growth_trends
            }
            
        except Exception as e:
            current_app.logger.error(f"Error in financial insights: {e}")
            return {'error': str(e)}

    def get_comprehensive_dashboard(self) -> Dict[str, Any]:
        """Get comprehensive analytics dashboard data"""
        try:
            dashboard_data = {
                'demographics': self.get_customer_demographics(),
                'accounts': self.get_account_analytics(),
                'conversations': self.get_conversation_analytics(),
                'behavior': self.get_customer_behavior_insights(),
                'financial': self.get_financial_insights(),
                'generated_at': datetime.now().isoformat(),
                'summary': {}
            }
            
            # Generate summary insights
            demographics = dashboard_data['demographics']
            accounts = dashboard_data['accounts']
            financial = dashboard_data['financial']
            
            summary = {
                'total_customers': demographics.get('total_customers', 0),
                'total_accounts': sum([acc['count'] for acc in accounts.get('account_types', [])]),
                'total_aum': financial.get('total_aum', 0),
                'avg_balance_per_account': financial.get('average_balance', 0),
                'primary_customer_type': max(demographics.get('customer_types', {}).items(), 
                                           key=lambda x: x[1], default=('N/A', 0))[0],
                'dominant_currency': accounts.get('currencies', [{}])[0].get('currency', 'N/A') if accounts.get('currencies') else 'N/A'
            }
            
            dashboard_data['summary'] = summary
            
            return dashboard_data
            
        except Exception as e:
            current_app.logger.error(f"Error generating comprehensive dashboard: {e}")
            return {}

    def generate_customer_insights(self, customer_id: str) -> Dict[str, Any]:
        """Generate insights for a specific customer"""
        try:
            cursor = self.db_service.connection.cursor(pymysql.cursors.DictCursor)
            
            # Customer basic info
            cursor.execute("""
                SELECT customer_type, first_name, surname, company_name, 
                       email, mobile_phone, created_at
                FROM customers 
                WHERE id = %s
            """, (customer_id,))
            customer_info = cursor.fetchone()
            
            if not customer_info:
                return {'error': 'Customer not found'}
            
            # Customer accounts
            cursor.execute("""
                SELECT account_number, category, online_actual_bal, 
                       currency_code, inactiv_marker, created_at
                FROM accounts 
                WHERE customer_id = %s
            """, (customer_id,))
            accounts = []
            total_balance = 0
            for row in cursor.fetchall():
                account_data = {
                    'account_number': row[0],
                    'category': row[1],
                    'balance': float(row[2]) if row[2] else 0,
                    'currency': row[3],
                    'status': 'Active' if row[4] == 'N' else 'Inactive',
                    'created_at': row[5].strftime('%Y-%m-%d') if row[5] else None
                }
                accounts.append(account_data)
                total_balance += account_data['balance']
            
            # Conversation history
            cursor.execute("""
                SELECT started_at, status, message_count, satisfaction_score
                FROM conversations 
                WHERE user_id = %s
                ORDER BY started_at DESC
                LIMIT 10
            """, (customer_id,))
            conversations = []
            for row in cursor.fetchall():
                conversations.append({
                    'date': row[0].strftime('%Y-%m-%d %H:%M') if row[0] else None,
                    'status': row[1],
                    'messages': row[2],
                    'satisfaction': row[3]
                })
            
            cursor.close()
            
            # Generate insights
            insights = {
                'customer_info': {
                    'type': customer_info[0],
                    'name': f"{customer_info[1]} {customer_info[2]}".strip() if customer_info[1] else customer_info[3],
                    'email': customer_info[4],
                    'phone': customer_info[5],
                    'customer_since': customer_info[6].strftime('%Y-%m-%d') if customer_info[6] else None
                },
                'account_summary': {
                    'total_accounts': len(accounts),
                    'total_balance': total_balance,
                    'account_types': list(set([acc['category'] for acc in accounts if acc['category']])),
                    'currencies': list(set([acc['currency'] for acc in accounts])),
                    'active_accounts': len([acc for acc in accounts if acc['status'] == 'Active'])
                },
                'engagement': {
                    'total_conversations': len(conversations),
                    'avg_satisfaction': sum([c['satisfaction'] for c in conversations if c['satisfaction']]) / len([c for c in conversations if c['satisfaction']]) if conversations else 0,
                    'last_interaction': conversations[0]['date'] if conversations else None
                },
                'accounts': accounts,
                'recent_conversations': conversations
            }
            
            return insights
            
        except Exception as e:
            current_app.logger.error(f"Error generating customer insights: {e}")
            return {'error': str(e)}

