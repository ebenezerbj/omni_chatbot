"""
Comprehensive Bank Knowledge Service
Contains all institutional knowledge about Amantin Financial Services
"""

from typing import Dict, List, Optional, Any
import json
from datetime import datetime

class BankKnowledgeService:
    """
    Centralized repository for all bank information and institutional knowledge
    """
    
    def __init__(self):
        self.knowledge_base = self._initialize_knowledge_base()
    
    def _initialize_knowledge_base(self) -> Dict[str, Any]:
        """Initialize comprehensive bank knowledge base"""
        return {
            "bank_info": self._get_bank_information(),
            "products_services": self._get_products_and_services(),
            "policies": self._get_policies_and_procedures(),
            "fees_rates": self._get_fees_and_rates(),
            "branches_atms": self._get_branches_and_atms(),
            "digital_services": self._get_digital_services(),
            "security": self._get_security_information(),
            "compliance": self._get_compliance_information(),
            "support": self._get_support_information(),
            "promotions": self._get_current_promotions(),
            "faqs": self._get_frequently_asked_questions()
        }
    
    def _get_bank_information(self) -> Dict[str, Any]:
        """Complete bank institutional information"""
        return {
            "name": "Amantin Financial Services",
            "established": "2020",
            "license_number": "AFS-2020-001",
            "headquarters": "Accra, Ghana",
            "mission": "To provide innovative financial solutions that empower individuals and businesses to achieve their financial goals",
            "vision": "To be Ghana's leading digital-first financial institution",
            "values": ["Innovation", "Integrity", "Customer-Centricity", "Excellence", "Community"],
            "chairman": "Dr. Kwame Asante",
            "ceo": "Ms. Abena Osei",
            "employees": 250,
            "customers": "50,000+",
            "assets": "GHS 500 Million",
            "rating": "A- (National Scale)",
            "certifications": ["ISO 27001", "PCI DSS", "BOG Compliant"],
            "awards": [
                "Best Digital Banking Innovation 2024",
                "Customer Service Excellence Award 2023",
                "Fintech Partnership of the Year 2023"
            ]
        }
    
    def _get_products_and_services(self) -> Dict[str, Any]:
        """Complete product and service catalog"""
        return {
            "accounts": {
                "savings": {
                    "basic_savings": {
                        "name": "Basic Savings Account",
                        "minimum_balance": "GHS 20",
                        "interest_rate": "4.5% p.a.",
                        "features": ["Free debit card", "Mobile banking", "Online banking", "SMS alerts"],
                        "monthly_fee": "GHS 2",
                        "target": "Young professionals, students"
                    },
                    "premium_savings": {
                        "name": "Premium Savings Account",
                        "minimum_balance": "GHS 1000",
                        "interest_rate": "6.5% p.a.",
                        "features": ["Premium debit card", "Free transfers", "Priority support", "Investment advisory"],
                        "monthly_fee": "Free",
                        "target": "High-income earners"
                    },
                    "student_savings": {
                        "name": "Student Savings Account",
                        "minimum_balance": "GHS 10",
                        "interest_rate": "5% p.a.",
                        "features": ["Student ID card integration", "Educational resources", "Parent/guardian oversight"],
                        "monthly_fee": "Free",
                        "target": "Students under 25"
                    }
                },
                "current": {
                    "personal_current": {
                        "name": "Personal Current Account",
                        "minimum_balance": "GHS 100",
                        "overdraft_facility": "Up to GHS 5,000",
                        "features": ["Checkbook", "Debit card", "Online banking", "Mobile banking"],
                        "monthly_fee": "GHS 5"
                    },
                    "business_current": {
                        "name": "Business Current Account",
                        "minimum_balance": "GHS 500",
                        "transaction_limits": "GHS 100,000 daily",
                        "features": ["Business debit card", "Payroll services", "Trade finance", "Cash management"],
                        "monthly_fee": "GHS 15"
                    }
                },
                "fixed_deposits": {
                    "short_term": {
                        "name": "Short-term Fixed Deposit",
                        "tenure": "3-12 months",
                        "interest_rate": "8-12% p.a.",
                        "minimum_amount": "GHS 500"
                    },
                    "long_term": {
                        "name": "Long-term Fixed Deposit",
                        "tenure": "1-5 years", 
                        "interest_rate": "12-18% p.a.",
                        "minimum_amount": "GHS 1,000"
                    }
                }
            },
            "loans": {
                "personal_loans": {
                    "quick_cash": {
                        "name": "Quick Cash Personal Loan",
                        "amount": "GHS 500 - GHS 50,000",
                        "tenure": "1-36 months",
                        "interest_rate": "18-24% p.a.",
                        "processing_time": "24 hours",
                        "requirements": ["Valid ID", "Income proof", "Bank statement"]
                    },
                    "salary_advance": {
                        "name": "Salary Advance Loan",
                        "amount": "Up to 3 months salary",
                        "tenure": "1-6 months",
                        "interest_rate": "15% p.a.",
                        "requirements": ["Salary account with Amantin", "3 months banking history"]
                    }
                },
                "business_loans": {
                    "sme_loan": {
                        "name": "SME Business Loan",
                        "amount": "GHS 5,000 - GHS 500,000",
                        "tenure": "6-60 months",
                        "interest_rate": "20-28% p.a.",
                        "requirements": ["Business registration", "Financial statements", "Collateral"]
                    },
                    "asset_finance": {
                        "name": "Asset Finance Loan",
                        "amount": "GHS 10,000 - GHS 1,000,000",
                        "tenure": "12-84 months",
                        "interest_rate": "18-25% p.a.",
                        "purpose": "Equipment, vehicles, machinery"
                    }
                },
                "mortgages": {
                    "home_mortgage": {
                        "name": "Home Purchase Mortgage",
                        "amount": "Up to GHS 2,000,000",
                        "tenure": "5-25 years",
                        "interest_rate": "16-22% p.a.",
                        "down_payment": "20-30%",
                        "requirements": ["Property valuation", "Income verification", "Legal documentation"]
                    }
                }
            },
            "cards": {
                "debit_cards": {
                    "basic_debit": {
                        "name": "Basic Visa Debit Card",
                        "annual_fee": "GHS 20",
                        "withdrawal_limit": "GHS 2,000/day",
                        "purchase_limit": "GHS 5,000/day",
                        "features": ["Local ATM access", "POS payments", "Online payments"]
                    },
                    "premium_debit": {
                        "name": "Premium Visa Debit Card",
                        "annual_fee": "GHS 50",
                        "withdrawal_limit": "GHS 5,000/day",
                        "purchase_limit": "GHS 20,000/day",
                        "features": ["International ATM access", "Priority support", "Travel insurance"]
                    }
                },
                "credit_cards": {
                    "classic_credit": {
                        "name": "Classic Credit Card",
                        "annual_fee": "GHS 100",
                        "credit_limit": "GHS 5,000 - GHS 50,000",
                        "interest_rate": "24% p.a.",
                        "benefits": ["Cash back", "Payment flexibility", "Emergency cash"]
                    }
                }
            },
            "digital_services": {
                "mobile_banking": {
                    "name": "Amantin Mobile App",
                    "features": ["Balance inquiry", "Fund transfers", "Bill payments", "Loan applications", "Investment management"],
                    "availability": "24/7",
                    "platforms": ["iOS", "Android"]
                },
                "online_banking": {
                    "name": "Amantin Online Banking",
                    "features": ["Account management", "Transaction history", "Statement downloads", "Standing orders"],
                    "security": ["Two-factor authentication", "SSL encryption", "Session timeout"]
                },
                "ussd_banking": {
                    "code": "*920#",
                    "services": ["Balance inquiry", "Mini statement", "Airtime purchase", "Fund transfer"]
                }
            }
        }
    
    def _get_policies_and_procedures(self) -> Dict[str, Any]:
        """Bank policies and operational procedures"""
        return {
            "account_opening": {
                "individual": {
                    "required_documents": ["Valid national ID", "Proof of address", "Initial deposit"],
                    "minimum_age": 18,
                    "processing_time": "Same day",
                    "verification_process": ["Identity verification", "Address confirmation", "Biometric capture"]
                },
                "business": {
                    "required_documents": ["Business registration", "Tax certificate", "Director IDs", "Business permit"],
                    "processing_time": "1-3 business days",
                    "minimum_balance": "GHS 500"
                }
            },
            "transaction_limits": {
                "daily_limits": {
                    "atm_withdrawal": "GHS 2,000",
                    "pos_transactions": "GHS 20,000",
                    "online_transfers": "GHS 50,000",
                    "mobile_transfers": "GHS 10,000"
                },
                "monthly_limits": {
                    "total_withdrawals": "GHS 100,000",
                    "international_transfers": "USD 10,000"
                }
            },
            "dispute_resolution": {
                "complaint_channels": ["Branch visit", "Phone: 0302-123-456", "Email: complaints@amantin.com", "Online form"],
                "resolution_timeline": "5-10 business days",
                "escalation_process": ["Branch Manager", "Regional Manager", "Head Office", "Bank of Ghana"]
            },
            "privacy_policy": {
                "data_collection": "Personal and financial information for service delivery",
                "data_sharing": "Limited to regulatory requirements and service partners",
                "retention_period": "7 years after account closure",
                "customer_rights": ["Access", "Correction", "Deletion", "Portability"]
            }
        }
    
    def _get_fees_and_rates(self) -> Dict[str, Any]:
        """Current fees and interest rates"""
        return {
            "account_fees": {
                "savings_account": "GHS 2/month",
                "current_account": "GHS 5/month",
                "account_closure": "GHS 20",
                "statement_reprinting": "GHS 5 per statement"
            },
            "transaction_fees": {
                "own_atm_withdrawal": "Free (first 4), GHS 1 thereafter",
                "other_atm_withdrawal": "GHS 2",
                "pos_transaction": "Free",
                "online_transfer": "GHS 1",
                "mobile_transfer": "GHS 0.50",
                "international_transfer": "GHS 50 + 0.1% of amount"
            },
            "card_fees": {
                "debit_card_issuance": "GHS 20",
                "debit_card_replacement": "GHS 30",
                "credit_card_annual": "GHS 100",
                "pin_reset": "GHS 5"
            },
            "loan_rates": {
                "personal_loan": "18-24% p.a.",
                "business_loan": "20-28% p.a.",
                "mortgage": "16-22% p.a.",
                "overdraft": "24% p.a."
            },
            "deposit_rates": {
                "savings_account": "4.5-6.5% p.a.",
                "fixed_deposit_3m": "8% p.a.",
                "fixed_deposit_6m": "10% p.a.",
                "fixed_deposit_12m": "12% p.a."
            }
        }
    
    def _get_branches_and_atms(self) -> Dict[str, Any]:
        """Branch and ATM network information"""
        return {
            "branches": {
                "head_office": {
                    "name": "Amantin Head Office",
                    "address": "Ring Road Central, Accra",
                    "phone": "0302-123-456",
                    "hours": "Mon-Fri: 8:30AM-4:00PM",
                    "services": ["All banking services", "Investment advisory", "Corporate banking"]
                },
                "east_legon": {
                    "name": "East Legon Branch",
                    "address": "East Legon, Accra",
                    "phone": "0302-234-567",
                    "hours": "Mon-Fri: 8:30AM-4:00PM, Sat: 9:00AM-1:00PM",
                    "services": ["Retail banking", "Loans", "Card services"]
                },
                "kumasi": {
                    "name": "Kumasi Branch",
                    "address": "Prempeh II Street, Kumasi",
                    "phone": "032-567-890",
                    "hours": "Mon-Fri: 8:30AM-4:00PM",
                    "services": ["Retail banking", "Business banking", "Foreign exchange"]
                }
            },
            "atms": {
                "network_size": "50+ ATMs nationwide",
                "locations": ["All branches", "Shopping malls", "Universities", "Hospitals", "Airports"],
                "services": ["Cash withdrawal", "Balance inquiry", "Mini statement", "PIN change"],
                "network_partners": ["Ghana Interbank Settlement", "Visa", "GhIPSS"]
            }
        }
    
    def _get_digital_services(self) -> Dict[str, Any]:
        """Digital banking services and features"""
        return {
            "mobile_app": {
                "name": "Amantin Mobile",
                "download_links": {
                    "ios": "https://apps.apple.com/amantin-mobile",
                    "android": "https://play.google.com/store/apps/amantin"
                },
                "features": [
                    "Account balance and statements",
                    "Fund transfers (own/other banks)",
                    "Bill payments (utilities, schools, insurance)",
                    "Airtime and data purchases",
                    "Loan applications and management",
                    "Fixed deposit investments",
                    "Card management and controls",
                    "Branch and ATM locator",
                    "Customer support chat"
                ],
                "security": ["Biometric login", "PIN protection", "Device registration", "Transaction OTP"]
            },
            "internet_banking": {
                "website": "https://online.amantin.com",
                "features": [
                    "Comprehensive account management",
                    "Detailed transaction history",
                    "Statement downloads (PDF/Excel)",
                    "Standing order management",
                    "Bulk payments",
                    "Investment portfolio tracking",
                    "Document uploads",
                    "Service requests"
                ]
            },
            "api_services": {
                "for_businesses": [
                    "Payment gateway integration",
                    "Account verification API",
                    "Bulk payment processing",
                    "Transaction notification webhooks"
                ]
            }
        }
    
    def _get_security_information(self) -> Dict[str, Any]:
        """Security policies and fraud prevention"""
        return {
            "authentication": {
                "factors": ["Something you know (PIN/Password)", "Something you have (Device/Card)", "Something you are (Biometrics)"],
                "methods": ["SMS OTP", "Push notifications", "Biometric verification", "Hardware tokens"]
            },
            "fraud_prevention": {
                "monitoring": "24/7 transaction monitoring",
                "alerts": ["Unusual activity", "Large transactions", "Location changes", "Device changes"],
                "response": ["Immediate account freeze", "Customer notification", "Investigation team", "Law enforcement liaison"]
            },
            "data_protection": {
                "encryption": ["256-bit SSL", "End-to-end encryption", "Database encryption"],
                "compliance": ["Data Protection Act", "Payment Card Industry DSS", "Bank of Ghana guidelines"],
                "backups": ["Daily encrypted backups", "Offsite storage", "Disaster recovery"]
            },
            "customer_education": [
                "Never share PINs or passwords",
                "Verify bank communications",
                "Use secure networks",
                "Monitor account regularly",
                "Report suspicious activity immediately"
            ]
        }
    
    def _get_compliance_information(self) -> Dict[str, Any]:
        """Regulatory compliance and legal information"""
        return {
            "regulations": {
                "bank_of_ghana": "Licensed and regulated by Bank of Ghana",
                "aml_cft": "Anti-Money Laundering and Counter Financing of Terrorism compliance",
                "kyc": "Know Your Customer procedures",
                "data_protection": "Ghana Data Protection Act compliance"
            },
            "reporting": {
                "regulatory_reports": "Monthly, quarterly, and annual reports to BoG",
                "audit": "Annual external audit by certified auditors",
                "internal_controls": "Quarterly internal audit and risk assessment"
            }
        }
    
    def _get_support_information(self) -> Dict[str, Any]:
        """Customer support channels and information"""
        return {
            "contact_channels": {
                "phone": {
                    "general": "0302-123-456",
                    "cards": "0302-234-567", 
                    "loans": "0302-345-678",
                    "corporate": "0302-456-789"
                },
                "email": {
                    "general": "info@amantin.com",
                    "support": "support@amantin.com",
                    "complaints": "complaints@amantin.com",
                    "corporate": "corporate@amantin.com"
                },
                "digital": {
                    "website_chat": "Available 24/7",
                    "mobile_app_chat": "Integrated support",
                    "social_media": ["Facebook", "Twitter", "LinkedIn", "Instagram"]
                }
            },
            "service_hours": {
                "phone_support": "24/7",
                "branch_support": "Mon-Fri: 8:30AM-4:00PM",
                "online_chat": "24/7",
                "email_response": "Within 24 hours"
            },
            "languages": ["English", "Twi", "Ga", "Ewe", "French"]
        }
    
    def _get_current_promotions(self) -> Dict[str, Any]:
        """Current promotions and campaigns"""
        return {
            "active_promotions": {
                "new_customer": {
                    "name": "Welcome Bonus 2024",
                    "description": "Get GHS 100 bonus for opening account with GHS 1000",
                    "valid_until": "2024-12-31",
                    "conditions": ["Minimum deposit GHS 1000", "Account active for 3 months"]
                },
                "student_offer": {
                    "name": "Student Banking Package",
                    "description": "Free banking for students with valid student ID",
                    "benefits": ["No monthly fees", "Free debit card", "Free online banking"],
                    "valid_until": "2024-08-31"
                },
                "digital_adoption": {
                    "name": "Go Digital Rewards",
                    "description": "Earn rewards for using mobile and online banking",
                    "rewards": ["Cash back on transactions", "Reduced fees", "Priority support"],
                    "valid_until": "2024-10-31"
                }
            }
        }
    
    def _get_frequently_asked_questions(self) -> Dict[str, Any]:
        """Common customer questions and answers"""
        return {
            "account_opening": {
                "q": "How long does it take to open an account?",
                "a": "Individual accounts can be opened same day with proper documentation. Business accounts take 1-3 business days."
            },
            "mobile_banking": {
                "q": "How do I reset my mobile banking password?",
                "a": "Visit any branch with your ID or call customer service at 0302-123-456 for assistance."
            },
            "international_transfers": {
                "q": "Can I send money internationally?",
                "a": "Yes, we offer international transfers through SWIFT network. Fees start at GHS 50 plus 0.1% of amount."
            },
            "loan_application": {
                "q": "How quickly can I get a loan?",
                "a": "Personal loans can be approved within 24 hours. Business loans take 3-7 days depending on documentation."
            }
        }
    
    def get_knowledge_by_category(self, category: str) -> Dict[str, Any]:
        """Get knowledge base information by category"""
        return self.knowledge_base.get(category, {})
    
    def search_knowledge(self, query: str) -> List[Dict[str, Any]]:
        """Search across all knowledge base categories"""
        results = []
        query_lower = query.lower()
        
        for category, content in self.knowledge_base.items():
            if self._search_in_content(content, query_lower):
                results.append({
                    "category": category,
                    "content": content,
                    "relevance": self._calculate_relevance(content, query_lower)
                })
        
        # Sort by relevance
        results.sort(key=lambda x: x["relevance"], reverse=True)
        return results
    
    def _search_in_content(self, content: Any, query: str) -> bool:
        """Recursively search for query in content"""
        if isinstance(content, dict):
            return any(self._search_in_content(v, query) for v in content.values())
        elif isinstance(content, list):
            return any(self._search_in_content(item, query) for item in content)
        elif isinstance(content, str):
            return query in content.lower()
        return False
    
    def _calculate_relevance(self, content: Any, query: str) -> float:
        """Calculate relevance score for search results"""
        # Simple relevance scoring - can be enhanced
        if isinstance(content, str):
            return content.lower().count(query)
        elif isinstance(content, dict):
            return sum(self._calculate_relevance(v, query) for v in content.values())
        elif isinstance(content, list):
            return sum(self._calculate_relevance(item, query) for item in content)
        return 0.0
    
    def get_contextual_information(self, intent: str, entities: Dict = None) -> Dict[str, Any]:
        """Get contextual bank information based on detected intent and entities"""
        context_mapping = {
            'balance_inquiry': ['products_services', 'digital_services', 'fees_rates'],
            'loan_inquiry': ['products_services', 'fees_rates', 'policies'],
            'card_services': ['products_services', 'fees_rates', 'branches_atms'],
            'technical_support': ['digital_services', 'support', 'security'],
            'investment_inquiry': ['products_services', 'fees_rates', 'compliance'],
            'branch_inquiry': ['branches_atms', 'support'],
            'complaint': ['support', 'policies', 'compliance']
        }
        
        relevant_categories = context_mapping.get(intent, ['bank_info', 'support'])
        
        context_info = {}
        for category in relevant_categories:
            context_info[category] = self.get_knowledge_by_category(category)
        
        return context_info
