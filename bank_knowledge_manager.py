"""
Bank Knowledge Manager
Tool for adding and updating bank information
"""

import json
import sys
import os
from datetime import datetime

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

class BankKnowledgeManager:
    """Manager for updating and maintaining bank knowledge"""
    
    def __init__(self):
        self.knowledge_file = 'bank_knowledge_updates.json'
    
    def add_product(self, product_type, product_name, product_details):
        """Add a new banking product"""
        print(f"\n➕ Adding {product_type}: {product_name}")
        
        # Validate required fields
        required_fields = ['name', 'features']
        for field in required_fields:
            if field not in product_details:
                print(f"❌ Error: Missing required field '{field}'")
                return False
        
        # Save to knowledge updates
        update_data = {
            'type': 'product_addition',
            'category': product_type,
            'product_name': product_name,
            'details': product_details,
            'timestamp': datetime.now().isoformat()
        }
        
        self._save_update(update_data)
        print(f"✅ Successfully added {product_name}")
        return True
    
    def add_promotion(self, promo_name, promo_details):
        """Add a new promotion"""
        print(f"\n🎉 Adding Promotion: {promo_name}")
        
        required_fields = ['description', 'valid_until']
        for field in required_fields:
            if field not in promo_details:
                print(f"❌ Error: Missing required field '{field}'")
                return False
        
        update_data = {
            'type': 'promotion_addition',
            'promo_name': promo_name,
            'details': promo_details,
            'timestamp': datetime.now().isoformat()
        }
        
        self._save_update(update_data)
        print(f"✅ Successfully added promotion {promo_name}")
        return True
    
    def add_faq(self, question, answer, category="general"):
        """Add a new FAQ"""
        print(f"\n❓ Adding FAQ: {question[:50]}...")
        
        update_data = {
            'type': 'faq_addition',
            'question': question,
            'answer': answer,
            'category': category,
            'timestamp': datetime.now().isoformat()
        }
        
        self._save_update(update_data)
        print(f"✅ Successfully added FAQ")
        return True
    
    def update_rates(self, rate_updates):
        """Update interest rates and fees"""
        print(f"\n📊 Updating Rates and Fees")
        
        update_data = {
            'type': 'rates_update',
            'updates': rate_updates,
            'timestamp': datetime.now().isoformat()
        }
        
        self._save_update(update_data)
        print(f"✅ Successfully updated rates")
        return True
    
    def add_branch(self, branch_name, branch_details):
        """Add a new branch"""
        print(f"\n🏢 Adding Branch: {branch_name}")
        
        required_fields = ['address', 'phone', 'hours']
        for field in required_fields:
            if field not in branch_details:
                print(f"❌ Error: Missing required field '{field}'")
                return False
        
        update_data = {
            'type': 'branch_addition',
            'branch_name': branch_name,
            'details': branch_details,
            'timestamp': datetime.now().isoformat()
        }
        
        self._save_update(update_data)
        print(f"✅ Successfully added branch {branch_name}")
        return True
    
    def _save_update(self, update_data):
        """Save update to file"""
        try:
            # Load existing updates
            updates = []
            if os.path.exists(self.knowledge_file):
                with open(self.knowledge_file, 'r') as f:
                    updates = json.load(f)
            
            # Add new update
            updates.append(update_data)
            
            # Save back to file
            with open(self.knowledge_file, 'w') as f:
                json.dump(updates, f, indent=2)
                
        except Exception as e:
            print(f"❌ Error saving update: {e}")
    
    def show_interactive_menu(self):
        """Show interactive menu for adding knowledge"""
        while True:
            print("\n" + "="*50)
            print("🏦 AMANTIN BANK KNOWLEDGE MANAGER")
            print("="*50)
            print("1. Add New Product")
            print("2. Add Promotion") 
            print("3. Add FAQ")
            print("4. Update Rates")
            print("5. Add Branch")
            print("6. View Knowledge Summary")
            print("7. Exit")
            
            choice = input("\nSelect an option (1-7): ").strip()
            
            if choice == '1':
                self._add_product_interactive()
            elif choice == '2':
                self._add_promotion_interactive()
            elif choice == '3':
                self._add_faq_interactive()
            elif choice == '4':
                self._update_rates_interactive()
            elif choice == '5':
                self._add_branch_interactive()
            elif choice == '6':
                self._show_knowledge_summary()
            elif choice == '7':
                print("👋 Goodbye!")
                break
            else:
                print("❌ Invalid option. Please try again.")
    
    def _add_product_interactive(self):
        """Interactive product addition"""
        print("\n➕ ADD NEW PRODUCT")
        print("-" * 20)
        
        product_type = input("Product type (savings/loans/cards/investment): ").strip()
        product_name = input("Product name: ").strip()
        
        if not product_type or not product_name:
            print("❌ Product type and name are required")
            return
        
        # Get product details
        details = {
            'name': input("Display name: ").strip() or product_name,
            'features': input("Key features (comma-separated): ").strip().split(','),
            'minimum_amount': input("Minimum amount/balance: ").strip(),
            'interest_rate': input("Interest rate: ").strip(),
            'fees': input("Associated fees: ").strip(),
            'requirements': input("Requirements (comma-separated): ").strip().split(','),
            'target_audience': input("Target audience: ").strip()
        }
        
        # Clean up empty values
        details = {k: v for k, v in details.items() if v}
        
        self.add_product(product_type, product_name, details)
    
    def _add_promotion_interactive(self):
        """Interactive promotion addition"""
        print("\n🎉 ADD NEW PROMOTION")
        print("-" * 20)
        
        promo_name = input("Promotion name: ").strip()
        if not promo_name:
            print("❌ Promotion name is required")
            return
        
        details = {
            'name': promo_name,
            'description': input("Description: ").strip(),
            'benefits': input("Benefits (comma-separated): ").strip().split(','),
            'conditions': input("Conditions (comma-separated): ").strip().split(','),
            'valid_until': input("Valid until (YYYY-MM-DD): ").strip(),
            'target_customers': input("Target customers: ").strip()
        }
        
        # Clean up empty values
        details = {k: v for k, v in details.items() if v}
        
        self.add_promotion(promo_name, details)
    
    def _add_faq_interactive(self):
        """Interactive FAQ addition"""
        print("\n❓ ADD NEW FAQ")
        print("-" * 20)
        
        question = input("Question: ").strip()
        answer = input("Answer: ").strip()
        category = input("Category (optional): ").strip() or "general"
        
        if not question or not answer:
            print("❌ Question and answer are required")
            return
        
        self.add_faq(question, answer, category)
    
    def _update_rates_interactive(self):
        """Interactive rates update"""
        print("\n📊 UPDATE RATES")
        print("-" * 20)
        
        updates = {}
        
        # Account rates
        if input("Update savings rates? (y/n): ").lower() == 'y':
            updates['savings_rate'] = input("New savings rate: ").strip()
        
        if input("Update loan rates? (y/n): ").lower() == 'y':
            updates['loan_rate'] = input("New loan rate: ").strip()
        
        # Fees
        if input("Update transaction fees? (y/n): ").lower() == 'y':
            updates['transaction_fees'] = input("New transaction fees: ").strip()
        
        if updates:
            self.update_rates(updates)
        else:
            print("❌ No updates provided")
    
    def _add_branch_interactive(self):
        """Interactive branch addition"""
        print("\n🏢 ADD NEW BRANCH")
        print("-" * 20)
        
        branch_name = input("Branch name: ").strip()
        if not branch_name:
            print("❌ Branch name is required")
            return
        
        details = {
            'name': branch_name,
            'address': input("Address: ").strip(),
            'phone': input("Phone: ").strip(),
            'hours': input("Operating hours: ").strip(),
            'services': input("Services available (comma-separated): ").strip().split(','),
            'manager': input("Branch manager: ").strip()
        }
        
        # Clean up empty values
        details = {k: v for k, v in details.items() if v}
        
        self.add_branch(branch_name, details)
    
    def _show_knowledge_summary(self):
        """Show summary of current knowledge"""
        print("\n📚 KNOWLEDGE BASE SUMMARY")
        print("-" * 30)
        
        try:
            from app.services.bank_knowledge_service import BankKnowledgeService
            bank_knowledge = BankKnowledgeService()
            
            categories = bank_knowledge.knowledge_base.keys()
            print(f"📊 Total Categories: {len(categories)}")
            
            for category in categories:
                content = bank_knowledge.knowledge_base[category]
                if isinstance(content, dict):
                    print(f"• {category.replace('_', ' ').title()}: {len(content)} items")
                else:
                    print(f"• {category.replace('_', ' ').title()}: Available")
            
            # Show recent updates
            if os.path.exists(self.knowledge_file):
                with open(self.knowledge_file, 'r') as f:
                    updates = json.load(f)
                
                print(f"\n📝 Recent Updates: {len(updates)}")
                for update in updates[-5:]:  # Show last 5 updates
                    print(f"• {update['type']}: {update.get('timestamp', 'Unknown time')}")
            
        except Exception as e:
            print(f"❌ Error loading knowledge summary: {e}")

def main():
    """Main function"""
    print("🏦 Welcome to Amantin Bank Knowledge Manager!")
    print("This tool helps you add and update bank information for the chatbot.")
    
    manager = BankKnowledgeManager()
    
    # Check if running interactively
    if len(sys.argv) == 1:
        manager.show_interactive_menu()
    else:
        # Command line usage examples
        print("\nCommand line usage examples:")
        print("python bank_knowledge_manager.py --interactive")
        print("Or run without arguments for interactive mode")

if __name__ == '__main__':
    main()
