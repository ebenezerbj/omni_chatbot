#!/usr/bin/env python3
"""
NLP Service Intent Integration
Add these patterns to your NLP service
"""

# Add these patterns to NLPService.intent_patterns dictionary
PRIORITY_INTENT_PATTERNS = {
    'loan_inquiry': [
        r'\b(loan|loans)\s*(information|info|details|help)\b',
        r'\b(personal|business|home|mortgage|car)\s*(loan|loans)\b',
        r'\b(apply|applying)\s*(for\s*)?(loan|loans)\b',
        r'\b(borrow|borrowing)\s*(money|cash|funds)\b',
        r'\b(loan|loans)\s*(rate|rates|interest|amount|eligibility)\b',
    ],
    'account_inquiry': [
        r'\b(account|accounts)\s*(type|types|kind|option|information)\b',
        r'\b(savings|current|checking|fixed|deposit)\s*(account|accounts)\b',
        r'\b(account|accounts)\s*(feature|features|benefit|benefits)\b',
        r'\b(minimum|balance|requirement|requirements)\b',
        r'\b(account|accounts)\s*(fee|fees|charge|charges)\b',
    ],
    'card_inquiry': [
        r'\b(card|cards)\s*(type|types|kind|information|details)\b',
        r'\b(debit|credit)\s*(card|cards)\b',
        r'\b(card|cards)\s*(application|apply|applying)\b',
        r'\b(card|cards)\s*(benefit|benefits|feature|features)\b',
        r'\b(visa|mastercard|atm)\s*(card|cards)\b',
    ],
    'digital_banking_inquiry': [
        r'\b(mobile|online|internet|digital)\s*(banking|bank)\b',
        r'\b(mobile|banking)\s*(app|application)\b',
        r'\b(online\s*)?(transfer|payment|bill)\b',
        r'\b(ussd|sms)\s*(banking|bank|code)\b',
        r'\b(digital\s*)?(service|services)\b',
    ],
    'branch_atm_inquiry': [
        r'\b(branch|branches)\s*(location|address|near|nearest)\b',
        r'\b(atm|atms)\s*(location|near|nearest)\b',
        r'\b(find|locate|where)\s*(branch|atm|office)\b',
        r'\b(branch|branches)\s*(hour|hours|time|timing)\b',
        r'\b(contact|phone|address)\s*(information|details)\b',
    ],
    'fees_rates_inquiry': [
        r'\b(fee|fees|charge|charges)\s*(information|details|list)\b',
        r'\b(interest|rate|rates)\s*(information|current|latest)\b',
        r'\b(how\s*much|cost|price|pricing)\b',
        r'\b(account|transaction|service)\s*(fee|fees|charge|charges)\b',
        r'\b(deposit|loan|savings)\s*(rate|rates|interest)\b',
    ],
    'support_complaint': [
        r'\b(help|support|assistance)\s*(me|with|customer|service)?\b',
        r'\b(complain|complaint|complains|problem|issue)\b',
        r'\b(customer\s*)?(support|service|care)\b',
        r'\b(speak|talk)\s*(to|with)\s*(someone|agent|manager)\b',
        r'\b(resolve|fix|solve)\s*(issue|problem)\b',
    ],
    'security_fraud': [
        r'\b(security|secure|safety|protection)\b',
        r'\b(fraud|scam|phishing|suspicious)\b',
        r'\b(password|pin|authentication)\s*(reset|change|help)\b',
        r'\b(account\s*)?(security|safety|protection)\b',
        r'\b(report|suspect)\s*(fraud|scam|suspicious)\b',
    ],
    'bank_information': [
        r'\b(about|information)\s*(bank|amantin|company)\b',
        r'\b(bank\s*)?(history|background|establishment)\b',
        r'\b(contact|address|location)\s*(information|details)\b',
        r'\b(working|business)\s*(hour|hours|time)\b',
        r'\b(bank\s*)?(license|registration|certification)\b',
    ],
    'promotions_offers': [
        r'\b(promotion|promotions|offer|offers)\b',
        r'\b(special|current|latest)\s*(deal|deals|offer|offers)\b',
        r'\b(discount|bonus|reward|rewards)\b',
        r'\b(campaign|promo|special)\b',
        r'\b(new\s*)?(customer|account)\s*(bonus|offer)\b',
    ],

}

def integrate_patterns_to_nlp_service():
    """
    Integration instructions for NLPService:
    
    1. Open app/services/nlp_service.py
    2. Find the __init__ method and self.intent_patterns
    3. Add the patterns from PRIORITY_INTENT_PATTERNS
    
    Example:
    self.intent_patterns.update(PRIORITY_INTENT_PATTERNS)
    """
    pass

if __name__ == "__main__":
    print("Priority Intent Patterns Generated")
    print(f"Patterns for {len(PRIORITY_INTENT_PATTERNS)} intents")
    print("Ready for integration into NLP service")
