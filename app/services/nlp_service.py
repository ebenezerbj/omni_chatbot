"""
Natural Language Processing service for the AI Customer Service Chatbot
Addresses modern communication gaps through advanced text analysis
"""

import re
import nltk
# import spacy  # Temporarily disabled due to compilation issues
from textblob import TextBlob
from typing import Dict, List
from datetime import datetime
import logging

# Initialize logging
logger = logging.getLogger(__name__)

class NLPService:
    """
    Comprehensive NLP service that addresses communication gaps through
    intelligent text analysis, intent recognition, and sentiment analysis
    """
    
    def __init__(self):
        self.nlp_model = None
        self.intent_patterns = {
        # Priority Banking Intents - Added by Integration Script
        'loan_inquiry': [
            r'\b(loan|loans)\s*(information|info|details|help)\b',
            r'\b(personal|business|home|mortgage|car)\s*(loan|loans)\b',
            r'\b(apply|applying)\s*(for\s*)?(loan|loans)\b',
            r'\b(borrow|borrowing)\s*(money|cash|funds)\b',
            r'\b(loan|loans)\s*(rate|rates|interest|amount|eligibility)\b'
        ],
        'account_inquiry': [
            r'\b(account|accounts)\s*(type|types|kind|option|information)\b',
            r'\b(savings|current|checking|fixed|deposit)\s*(account|accounts)\b',
            r'\b(account|accounts)\s*(feature|features|benefit|benefits)\b',
            r'\b(minimum|balance|requirement|requirements)\b',
            r'\b(account|accounts)\s*(fee|fees|charge|charges)\b'
        ],
        'card_inquiry': [
            r'\b(card|cards)\s*(type|types|kind|information|details)\b',
            r'\b(debit|credit)\s*(card|cards)\b',
            r'\b(card|cards)\s*(application|apply|applying)\b',
            r'\b(card|cards)\s*(benefit|benefits|feature|features)\b',
            r'\b(visa|mastercard|atm)\s*(card|cards)\b'
        ],
        'digital_banking_inquiry': [
            r'\b(mobile|online|internet|digital)\s*(banking|bank)\b',
            r'\b(mobile|banking)\s*(app|application)\b',
            r'\b(online\s*)?(transfer|payment|bill)\b',
            r'\b(ussd|sms)\s*(banking|bank|code)\b',
            r'\b(digital\s*)?(service|services)\b'
        ],
        'branch_atm_inquiry': [
            r'\b(branch|branches)\s*(location|address|near|nearest)\b',
            r'\b(atm|atms)\s*(location|near|nearest)\b',
            r'\b(find|locate|where)\s*(branch|atm|office)\b',
            r'\b(branch|branches)\s*(hour|hours|time|timing)\b',
            r'\b(contact|phone|address)\s*(information|details)\b'
        ],
        'fees_rates_inquiry': [
            r'\b(fee|fees|charge|charges)\s*(information|details|list)\b',
            r'\b(interest|rate|rates)\s*(information|current|latest)\b',
            r'\b(how\s*much|cost|price|pricing)\b',
            r'\b(account|transaction|service)\s*(fee|fees|charge|charges)\b',
            r'\b(deposit|loan|savings)\s*(rate|rates|interest)\b'
        ],
        'support_complaint': [
            r'\b(help|support|assistance)\s*(me|with|customer|service)?\b',
            r'\b(complain|complaint|complains|problem|issue)\b',
            r'\b(customer\s*)?(support|service|care)\b',
            r'\b(speak|talk)\s*(to|with)\s*(someone|agent|manager)\b',
            r'\b(resolve|fix|solve)\s*(issue|problem)\b'
        ],
        'security_fraud': [
            r'\b(security|secure|safety|protection)\b',
            r'\b(fraud|scam|phishing|suspicious)\b',
            r'\b(password|pin|authentication)\s*(reset|change|help)\b',
            r'\b(account\s*)?(security|safety|protection)\b',
            r'\b(report|suspect)\s*(fraud|scam|suspicious)\b'
        ],
        'bank_information': [
            r'\b(about|information)\s*(bank|amantin|company)\b',
            r'\b(bank\s*)?(history|background|establishment)\b',
            r'\b(contact|address|location)\s*(information|details)\b',
            r'\b(working|business)\s*(hour|hours|time)\b',
            r'\b(bank\s*)?(license|registration|certification)\b'
        ],
        'promotions_offers': [
            r'\b(promotion|promotions|offer|offers)\b',
            r'\b(special|current|latest)\s*(deal|deals|offer|offers)\b',
            r'\b(discount|bonus|reward|rewards)\b',
            r'\b(campaign|promo|special)\b',
            r'\b(new\s*)?(customer|account)\s*(bonus|offer)\b'
        ],
        }
        self.entity_patterns = {}
        self.communication_patterns = {}
        self._initialize_models()
        self._load_patterns()
        # Initialize OpenAI service for advanced analysis
        self.openai_service = None
        self.hybrid_manager = None
        self._initialize_openai_service()
    
    def _initialize_openai_service(self):
        """Initialize OpenAI service for fallback analysis"""
        try:
            from app.services.openai_service import OpenAIService
            from app.services.hybrid_manager import HybridProcessingManager
            
            self.openai_service = OpenAIService()
            self.hybrid_manager = HybridProcessingManager()
            
            if self.openai_service.is_enabled():
                logger.info("OpenAI service integrated successfully")
            else:
                logger.info("OpenAI service available but not enabled (API key not configured)")
        except Exception as e:
            logger.warning(f"OpenAI service integration failed: {e}")
            self.openai_service = None
            self.hybrid_manager = None
    
    def _initialize_models(self):
        """Initialize NLP models and dependencies"""
        try:
            # Download required NLTK data
            required_nltk_data = ['punkt', 'stopwords', 'vader_lexicon', 'averaged_perceptron_tagger']
            for data in required_nltk_data:
                try:
                    nltk.data.find(f'tokenizers/{data}')
                except LookupError:
                    nltk.download(data, quiet=True)
            
            # Try to load spaCy model (fallback to basic processing if not available)
            try:
                import spacy
                self.nlp_model = spacy.load("en_core_web_sm")
            except (ImportError, IOError, OSError):
                logger.warning("spaCy model not available. Using basic NLP processing with NLTK and TextBlob.")
                self.nlp_model = None
                
        except Exception as e:
            logger.error(f"Error initializing NLP models: {e}")
            self.nlp_model = None
    
    def _load_patterns(self):
        """Load intent recognition and entity extraction patterns"""
        
        # Intent patterns - covers banking and financial services scenarios
        self.intent_patterns = {
            'greeting': [
                r'hello|hi|hey|good morning|good afternoon|good evening',
                r'welcome|greetings|salutations'
            ],
            'goodbye': [
                r'bye|goodbye|see you|farewell|thanks.*bye|thank you.*bye',
                r'that.*all|nothing else|end chat'
            ],
            'help': [
                r'help|assist|support|can you help',
                r'i need|what can you do|how.*work'
            ],
            'order_inquiry': [
                r'card.*order|checkbook|order.*card|debit.*card|credit.*card',
                r'where.*card|card status|track.*card|card.*delivery|pin.*mail'
            ],
            'account_help': [
                r'account|balance|login|password|username|online.*banking|sign in',
                r'can.*access|forgot.*password|reset.*password|account.*issue|account.*number'
            ],
            'account_opening': [
                r'open.*account|create.*account|new.*account|account.*opening',
                r'requirements.*account|what.*need.*open|how.*open.*account',
                r'requirements.*open|documents.*need|apply.*account|start.*account',
                r'what.*required|account.*requirements|open.*bank.*account',
                r'how.*create.*account|account.*application|minimum.*balance',
                r'susu.*account|salary.*account|savings.*account|current.*account',
                r'account.*types|types.*accounts|which.*account|what.*accounts'
            ],
            'technical_support': [
                r'error|bug|not working|broken|issue|problem|technical|app.*crash|website.*down',
                r'mobile.*banking|online.*banking|atm.*problem|can.*login|technical.*support'
            ],
            'billing_inquiry': [
                r'bill|billing|payment|charge|fee|invoice|refund|money|interest|rate',
                r'payment.*method|credit card|monthly.*fee|service.*charge|overdraft|balance.*due'
            ],
            'product_info': [
                r'loan|mortgage|savings|checking|investment|retirement|ira|401k|cd',
                r'tell me about|interest.*rate|credit.*card.*offer|savings.*account|loan.*rate'
            ],
            'complaint': [
                r'complain|dissatisfied|unhappy|terrible|horrible|awful|bad.*service',
                r'not happy|frustrated|angry|disappointed|poor.*service|dispute'
            ],
            'compliment': [
                r'thank you|thanks|great|excellent|wonderful|amazing|perfect',
                r'good job|well done|satisfied|happy with|love.*bank'
            ],
            'refund_request': [
                r'refund|dispute.*charge|chargeback|reverse.*payment|unauthorized.*charge',
                r'get.*money.*back|wrong.*charge|didn.*authorize|fraud'
            ],
            'shipping_inquiry': [
                r'card.*delivery|when.*card.*arrive|mail.*card|shipping.*address',
                r'delivery.*time|track.*card|card.*mail|pin.*mail|expedite.*delivery'
            ],
            'return_request': [
                r'cancel.*card|close.*account|stop.*payment|block.*card',
                r'deactivate.*card|freeze.*account|suspend.*card|cancel.*service'
            ],
            'transaction_inquiry': [
                r'transaction|payment|deposit|withdrawal|transfer|statement',
                r'recent.*activity|transaction.*history|pending.*payment'
            ],
            'balance_inquiry': [
                r'balance|what.*my.*balance|check.*balance|account.*balance|current.*balance',
                r'how.*much.*money|funds.*available|my.*account.*has|show.*balance'
            ],
            'authentication_attempt': [
                r'my.*account.*is|account.*number.*is|pin.*is|authenticate',
                r'login.*with|my.*account.*\d+|pin.*\d+|account.*\d+.*pin.*\d+'
            ],
            'authentication_help': [
                r'help.*auth|auth.*help|help.*login|login.*help|help.*authenticate',
                r'how.*authenticate|how.*login|what.*pin|forgot.*pin|need.*help.*auth',
                r'help.*with.*authentication|authentication.*help|how.*verify.*identity',
                r'what.*info.*need|what.*information.*need|help.*me.*login'
            ],
            'loan_inquiry': [
                r'loan|mortgage|borrow|credit|financing|apr|interest.*rate',
                r'personal.*loan|auto.*loan|home.*loan|apply.*loan|loan.*application'
            ],
            'investment_inquiry': [
                r'invest|investment|stocks|bonds|portfolio|retirement|401k|ira',
                r'financial.*planning|wealth.*management|mutual.*funds|market'
            ]
        }
        
        # Entity patterns - extract banking and financial information
        self.entity_patterns = {
            'account_number': [
                r'account\s*#?\s*([0-9]{8,})',
                r'account\s+(?:number|id)?\s*[:\-]?\s*([0-9]{8,})',
                r'#([0-9]{8,})'
            ],
            'card_number': [
                r'card\s*#?\s*([0-9]{4}[\s\-]?[0-9]{4}[\s\-]?[0-9]{4}[\s\-]?[0-9]{4})',
                r'([0-9]{4}[\s\-][0-9]{4}[\s\-][0-9]{4}[\s\-][0-9]{4})'
            ],
            'routing_number': [
                r'routing\s*#?\s*([0-9]{9})',
                r'routing\s+(?:number)?\s*[:\-]?\s*([0-9]{9})'
            ],
            'email': [
                r'([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})'
            ],
            'phone': [
                r'(\+?1?[-.\s]?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4})',
                r'(\d{3}[-.]?\d{3}[-.]?\d{4})'
            ],
            'money': [
                r'GHS\s*([0-9,]+\.?[0-9]*)',
                r'₵([0-9,]+\.?[0-9]*)',
                r'([0-9,]+\.?[0-9]*)\s*cedis?',
                r'([0-9,]+\.?[0-9]*)\s*GHS',
                r'\$([0-9,]+\.?[0-9]*)',
                r'([0-9,]+\.?[0-9]*)\s*dollars?',
                r'([0-9,]+\.?[0-9]*)\s*USD'
            ],
            'date': [
                r'(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})',
                r'(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+\d{4}',
                r'(today|tomorrow|yesterday|next week|last week)'
            ],
            'loan_type': [
                r'(personal.*loan|auto.*loan|car.*loan|mortgage|home.*loan|student.*loan)',
                r'(line.*credit|business.*loan|equipment.*loan)'
            ],
            'account_type': [
                r'(checking|savings|money.*market|cd|certificate.*deposit)',
                r'(business.*account|joint.*account|individual.*account)'
            ],
            'card_type': [
                r'(debit.*card|credit.*card|atm.*card|prepaid.*card)',
                r'(visa|mastercard|american.*express|discover)'
            ]
        }
        
        # Communication issue patterns
        self.communication_patterns = {
            'confusion_indicators': [
                r'confused|don.*understand|what.*mean|unclear|not clear',
                r'i.*lost|makes no sense|can.*explain|don.*get it'
            ],
            'frustration_indicators': [
                r'frustrated|annoyed|irritated|fed up|sick of',
                r'this is ridiculous|waste of time|terrible service'
            ],
            'urgency_indicators': [
                r'urgent|asap|immediately|right away|emergency|critical',
                r'need.*now|can.*wait|time sensitive|deadline'
            ],
            'repeat_indicators': [
                r'again|once more|repeat|told you already|said.*before',
                r'still.*problem|same.*issue|keep.*happening'
            ],
            'escalation_requests': [
                r'manager|supervisor|human|person|agent|representative',
                r'speak.*manager|talk.*human|real person|customer service'
            ]
        }
    
    def analyze_message(self, text: str, user_id: str = None, language: str = 'en', context: Dict = None) -> Dict:
        """
        Comprehensive message analysis addressing communication gaps
        Enhanced with OpenAI fallback for complex queries
        """
        try:
            if not text or not text.strip():
                return self._create_empty_analysis()
            
            text = text.strip()
            analysis = {
                'original_text': text,
                'language': language,
                'timestamp': datetime.utcnow().isoformat(),
                'user_id': user_id
            }
            
            # Basic text processing
            analysis.update(self._basic_text_analysis(text))
            
            # Intent recognition
            analysis['intent'] = self._recognize_intent(text)
            analysis['intent_confidence'] = self._calculate_intent_confidence(text, analysis['intent'])
            
            # Entity extraction
            entities_list = self._extract_entities(text)
            analysis['entities'] = entities_list
            
            # Check if we should use OpenAI for better analysis
            if self._should_use_openai_analysis(analysis):
                openai_analysis = self._get_openai_analysis(text, context)
                if openai_analysis and not openai_analysis.get('error'):
                    # Merge OpenAI results with existing analysis
                    analysis = self._merge_analysis_results(analysis, openai_analysis)
            
            # Sentiment analysis
            sentiment_data = self._analyze_sentiment(text)
            analysis.update(sentiment_data)
            
            # Communication gap detection
            analysis['communication_issues'] = self._detect_communication_issues(text)
            
            # Context and metadata
            analysis['metadata'] = self._extract_metadata(text)
            
            # Language and cultural considerations
            analysis['cultural_context'] = self._analyze_cultural_context(text, language)
            
            # Clarity and comprehension analysis
            analysis['clarity_score'] = self._calculate_clarity_score(text)
            analysis['complexity_score'] = self._calculate_complexity_score(text)
            
            return analysis
            
        except Exception as e:
            logger.error(f"Error analyzing message: {e}")
            return self._create_error_analysis(text)
    
    def _basic_text_analysis(self, text: str) -> Dict:
        """Perform basic text analysis"""
        try:
            # Clean and normalize text
            cleaned_text = self._clean_text(text)
            
            # Tokenization
            tokens = nltk.word_tokenize(cleaned_text.lower()) if cleaned_text else []
            
            # Remove stopwords
            stop_words = set(nltk.corpus.stopwords.words('english'))
            filtered_tokens = [word for word in tokens if word.lower() not in stop_words and len(word) > 1]
            
            # Basic statistics
            word_count = len(tokens)
            char_count = len(text)
            sentence_count = len(nltk.sent_tokenize(text)) if text else 0
            
            # Keyword extraction (simple frequency-based)
            keywords = self._extract_keywords(filtered_tokens)
            
            return {
                'cleaned_text': cleaned_text,
                'tokens': tokens,
                'filtered_tokens': filtered_tokens,
                'word_count': word_count,
                'char_count': char_count,
                'sentence_count': sentence_count,
                'keywords': keywords,
                'avg_word_length': sum(len(word) for word in tokens) / len(tokens) if tokens else 0
            }
            
        except Exception as e:
            logger.error(f"Error in basic text analysis: {e}")
            return {}
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        if not text:
            return ""
            
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text.strip())
        
        # Fix common contractions for better analysis
        contractions = {
            "won't": "will not", "can't": "cannot", "n't": " not",
            "'re": " are", "'ve": " have", "'ll": " will", "'d": " would",
            "'m": " am", "it's": "it is", "that's": "that is"
        }
        
        for contraction, expansion in contractions.items():
            text = text.replace(contraction, expansion)
        
        return text
    
    def _extract_keywords(self, tokens: List[str], max_keywords: int = 5) -> List[str]:
        """Extract keywords from tokens"""
        try:
            # Simple frequency-based keyword extraction
            word_freq = {}
            for token in tokens:
                if len(token) > 2:  # Ignore very short words
                    word_freq[token] = word_freq.get(token, 0) + 1
            
            # Sort by frequency and return top keywords
            sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
            return [word for word, freq in sorted_words[:max_keywords]]
            
        except Exception as e:
            logger.error(f"Error extracting keywords: {e}")
            return []
    
    def _recognize_intent(self, text: str) -> str:
        """Recognize user intent from text"""
        try:
            text_lower = text.lower()
            intent_scores = {}
            
            # Score each intent based on pattern matching
            for intent, patterns in self.intent_patterns.items():
                score = 0
                for pattern in patterns:
                    matches = len(re.findall(pattern, text_lower))
                    score += matches
                
                if score > 0:
                    intent_scores[intent] = score
            
            # Return the highest scoring intent with priority handling
            if intent_scores:
                max_score = max(intent_scores.values())
                # Get all intents with the maximum score
                top_intents = [intent for intent, score in intent_scores.items() if score == max_score]
                
                # Priority order for tie-breaking (more specific first)
                priority_order = ['account_opening', 'authentication_attempt', 'balance_inquiry', 'transaction_inquiry', 'account_help']
                
                # Return the highest priority intent among tied intents
                for priority_intent in priority_order:
                    if priority_intent in top_intents:
                        return priority_intent
                
                # If no priority match, return the first one
                return top_intents[0]
            
            # Fallback intent classification using keywords
            return self._fallback_intent_recognition(text_lower)
            
        except Exception as e:
            logger.error(f"Error recognizing intent: {e}")
            return 'unknown'
    
    def _fallback_intent_recognition(self, text: str) -> str:
        """Fallback intent recognition using keyword matching"""
        try:
            # Simple keyword-based classification with priority order
            if any(word in text for word in ['hello', 'hi', 'hey']):
                return 'greeting'
            elif any(word in text for word in ['bye', 'goodbye', 'thanks']):
                return 'goodbye'
            elif any(word in text for word in ['help', 'assist', 'support']):
                return 'help'
            # Check for account opening first (higher priority)
            elif any(phrase in text for phrase in ['open account', 'create account', 'new account', 'account opening', 'account requirements', 'requirements to open', 'requirements for account']):
                return 'account_opening'
            elif any(word in text for word in ['order', 'purchase', 'tracking']):
                return 'order_inquiry'
            elif any(word in text for word in ['account', 'login', 'password']):
                return 'account_help'
            elif any(word in text for word in ['problem', 'error', 'issue', 'bug']):
                return 'technical_support'
            elif any(word in text for word in ['refund', 'return', 'money back']):
                return 'refund_request'
            else:
                return 'general_inquiry'
                
        except Exception as e:
            logger.error(f"Error in fallback intent recognition: {e}")
            return 'unknown'
    
    def _calculate_intent_confidence(self, text: str, intent: str) -> float:
        """Calculate confidence score for recognized intent"""
        try:
            if intent == 'unknown':
                return 0.1
            
            if intent not in self.intent_patterns:
                return 0.5
            
            text_lower = text.lower()
            total_matches = 0
            total_patterns = len(self.intent_patterns[intent])
            
            for pattern in self.intent_patterns[intent]:
                matches = len(re.findall(pattern, text_lower))
                total_matches += matches
            
            # Calculate confidence based on matches
            if total_matches >= 3:  # Multiple strong matches
                confidence = 0.95
            elif total_matches >= 2:  # Good matches
                confidence = 0.85
            elif total_matches >= 1:  # Single match
                confidence = 0.75
            else:
                confidence = 0.5
            
            # Special boost for account_opening (critical intent)
            if intent == 'account_opening' and total_matches > 0:
                confidence = min(confidence + 0.1, 0.98)
            
            return round(confidence, 2)
            
        except Exception as e:
            logger.error(f"Error calculating intent confidence: {e}")
            return 0.5
    
    def _extract_entities(self, text: str) -> List[Dict]:
        """Extract named entities from text"""
        try:
            entities = []
            
            # Pattern-based entity extraction
            for entity_type, patterns in self.entity_patterns.items():
                for pattern in patterns:
                    matches = re.finditer(pattern, text, re.IGNORECASE)
                    for match in matches:
                        entities.append({
                            'type': entity_type,
                            'value': match.group(1) if match.groups() else match.group(0),
                            'start': match.start(),
                            'end': match.end(),
                            'confidence': 0.8
                        })
            
            # spaCy-based entity extraction if available
            if self.nlp_model:
                doc = self.nlp_model(text)
                for ent in doc.ents:
                    entities.append({
                        'type': ent.label_.lower(),
                        'value': ent.text,
                        'start': ent.start_char,
                        'end': ent.end_char,
                        'confidence': 0.9
                    })
            
            # Remove duplicates and sort by position
            unique_entities = []
            seen = set()
            for entity in entities:
                key = (entity['type'], entity['value'].lower())
                if key not in seen:
                    seen.add(key)
                    unique_entities.append(entity)
            
            return sorted(unique_entities, key=lambda x: x['start'])
            
        except Exception as e:
            logger.error(f"Error extracting entities: {e}")
            return []
    
    def _analyze_sentiment(self, text: str) -> Dict:
        """Analyze sentiment with multiple approaches"""
        try:
            sentiment_data = {
                'sentiment': 'neutral',
                'sentiment_score': 0.0,
                'confidence': 0.5
            }
            
            # TextBlob sentiment analysis
            try:
                blob = TextBlob(text)
                polarity = blob.sentiment.polarity
                subjectivity = blob.sentiment.subjectivity
                
                if polarity > 0.1:
                    sentiment_data['sentiment'] = 'positive'
                elif polarity < -0.1:
                    sentiment_data['sentiment'] = 'negative'
                else:
                    sentiment_data['sentiment'] = 'neutral'
                
                sentiment_data['sentiment_score'] = round(polarity, 3)
                sentiment_data['subjectivity'] = round(subjectivity, 3)
                sentiment_data['confidence'] = min(abs(polarity) + 0.3, 1.0)
                
            except Exception as e:
                logger.warning(f"TextBlob sentiment analysis failed: {e}")
            
            # NLTK VADER sentiment analysis (backup)
            try:
                from nltk.sentiment import SentimentIntensityAnalyzer
                sia = SentimentIntensityAnalyzer()
                scores = sia.polarity_scores(text)
                
                # Use VADER if TextBlob confidence is low
                if sentiment_data['confidence'] < 0.6:
                    compound_score = scores['compound']
                    if compound_score >= 0.05:
                        sentiment_data['sentiment'] = 'positive'
                    elif compound_score <= -0.05:
                        sentiment_data['sentiment'] = 'negative'
                    else:
                        sentiment_data['sentiment'] = 'neutral'
                    
                    sentiment_data['sentiment_score'] = round(compound_score, 3)
                    sentiment_data['confidence'] = min(abs(compound_score) + 0.4, 1.0)
                
                sentiment_data['vader_scores'] = scores
                
            except Exception as e:
                logger.warning(f"VADER sentiment analysis failed: {e}")
            
            return sentiment_data
            
        except Exception as e:
            logger.error(f"Error analyzing sentiment: {e}")
            return {
                'sentiment': 'neutral',
                'sentiment_score': 0.0,
                'confidence': 0.3
            }
    
    def _detect_communication_issues(self, text: str) -> List[Dict]:
        """Detect potential communication issues"""
        try:
            issues = []
            text_lower = text.lower()
            
            # Check each communication pattern
            for issue_type, patterns in self.communication_patterns.items():
                for pattern in patterns:
                    if re.search(pattern, text_lower):
                        severity = self._determine_issue_severity(issue_type, text_lower)
                        issues.append({
                            'type': issue_type,
                            'description': self._get_issue_description(issue_type),
                            'severity': severity,
                            'detected_pattern': pattern
                        })
                        break  # Only add one instance of each issue type
            
            # Additional communication issue detection
            issues.extend(self._detect_additional_issues(text_lower))
            
            return issues
            
        except Exception as e:
            logger.error(f"Error detecting communication issues: {e}")
            return []
    
    def _determine_issue_severity(self, issue_type: str, text: str) -> str:
        """Determine severity of communication issue"""
        severity_map = {
            'confusion_indicators': 'medium',
            'frustration_indicators': 'high',
            'urgency_indicators': 'high',
            'repeat_indicators': 'medium',
            'escalation_requests': 'critical'
        }
        
        base_severity = severity_map.get(issue_type, 'low')
        
        # Increase severity based on text intensity
        if any(word in text for word in ['very', 'extremely', 'really', 'totally']):
            severity_levels = {'low': 'medium', 'medium': 'high', 'high': 'critical'}
            base_severity = severity_levels.get(base_severity, base_severity)
        
        return base_severity
    
    def _get_issue_description(self, issue_type: str) -> str:
        """Get human-readable description of issue"""
        descriptions = {
            'confusion_indicators': 'User expressing confusion or lack of understanding',
            'frustration_indicators': 'User showing signs of frustration or annoyance',
            'urgency_indicators': 'User indicating urgent or time-sensitive request',
            'repeat_indicators': 'User repeating previous questions or concerns',
            'escalation_requests': 'User requesting to speak with human agent'
        }
        return descriptions.get(issue_type, 'Communication issue detected')
    
    def _detect_additional_issues(self, text: str) -> List[Dict]:
        """Detect additional communication issues"""
        issues = []
        
        try:
            # Long, complex sentences might indicate confusion
            sentences = nltk.sent_tokenize(text)
            avg_sentence_length = sum(len(s.split()) for s in sentences) / len(sentences) if sentences else 0
            
            if avg_sentence_length > 25:
                issues.append({
                    'type': 'complex_communication',
                    'description': 'User using very long, complex sentences',
                    'severity': 'low'
                })
            
            # Multiple question marks might indicate confusion
            question_marks = text.count('?')
            if question_marks >= 3:
                issues.append({
                    'type': 'excessive_questions',
                    'description': 'User asking multiple questions in one message',
                    'severity': 'medium'
                })
            
            # All caps might indicate shouting/frustration
            if len(re.findall(r'[A-Z]{3,}', text)) >= 2:
                issues.append({
                    'type': 'caps_usage',
                    'description': 'User using excessive capital letters',
                    'severity': 'medium'
                })
            
            return issues
            
        except Exception as e:
            logger.error(f"Error detecting additional issues: {e}")
            return []
    
    def _extract_metadata(self, text: str) -> Dict:
        """Extract metadata about the message"""
        try:
            metadata = {
                'has_questions': '?' in text,
                'has_exclamations': '!' in text,
                'has_urls': bool(re.search(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', text)),
                'has_emails': bool(re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)),
                'has_phone_numbers': bool(re.search(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', text)),
                'message_length_category': self._categorize_message_length(len(text)),
                'politeness_indicators': self._detect_politeness(text),
                'formality_level': self._assess_formality(text)
            }
            
            return metadata
            
        except Exception as e:
            logger.error(f"Error extracting metadata: {e}")
            return {}
    
    def _categorize_message_length(self, length: int) -> str:
        """Categorize message length"""
        if length < 20:
            return 'very_short'
        elif length < 100:
            return 'short'
        elif length < 300:
            return 'medium'
        elif length < 600:
            return 'long'
        else:
            return 'very_long'
    
    def _detect_politeness(self, text: str) -> List[str]:
        """Detect politeness indicators"""
        politeness_indicators = []
        text_lower = text.lower()
        
        polite_phrases = {
            'please': 'request_politeness',
            'thank you': 'gratitude',
            'thanks': 'gratitude',
            'excuse me': 'courtesy',
            'sorry': 'apology',
            'could you': 'polite_request',
            'would you': 'polite_request',
            'i appreciate': 'appreciation'
        }
        
        for phrase, indicator in polite_phrases.items():
            if phrase in text_lower and indicator not in politeness_indicators:
                politeness_indicators.append(indicator)
        
        return politeness_indicators
    
    def _assess_formality(self, text: str) -> str:
        """Assess the formality level of the text"""
        formal_indicators = ['therefore', 'furthermore', 'however', 'regarding', 'concerning']
        informal_indicators = ['gonna', 'wanna', 'yeah', 'ok', 'cool', 'awesome']
        
        text_lower = text.lower()
        formal_count = sum(1 for word in formal_indicators if word in text_lower)
        informal_count = sum(1 for word in informal_indicators if word in text_lower)
        
        if formal_count > informal_count:
            return 'formal'
        elif informal_count > formal_count:
            return 'informal'
        else:
            return 'neutral'
    
    def _analyze_cultural_context(self, text: str, language: str) -> Dict:
        """Analyze cultural context and communication style"""
        try:
            cultural_context = {
                'language': language,
                'communication_style': 'direct',  # Default
                'cultural_markers': []
            }
            
            # Detect communication style
            if language == 'en':
                # Direct vs indirect communication patterns
                indirect_markers = ['perhaps', 'maybe', 'might', 'could possibly', 'if you don\'t mind']
                direct_markers = ['need', 'want', 'must', 'should', 'have to']
                
                text_lower = text.lower()
                indirect_count = sum(1 for marker in indirect_markers if marker in text_lower)
                direct_count = sum(1 for marker in direct_markers if marker in text_lower)
                
                if indirect_count > direct_count:
                    cultural_context['communication_style'] = 'indirect'
                elif direct_count > 0:
                    cultural_context['communication_style'] = 'direct'
            
            return cultural_context
            
        except Exception as e:
            logger.error(f"Error analyzing cultural context: {e}")
            return {'language': language, 'communication_style': 'neutral', 'cultural_markers': []}
    
    def _calculate_clarity_score(self, text: str) -> float:
        """Calculate how clear and understandable the text is"""
        try:
            if not text:
                return 0.0
            
            score = 1.0
            
            # Penalize for excessive length without structure
            if len(text) > 500 and text.count('.') < 3:
                score -= 0.2
            
            # Penalize for too many technical terms (simple heuristic)
            words = text.split()
            long_words = [w for w in words if len(w) > 10]
            if len(long_words) / len(words) > 0.3:
                score -= 0.2
            
            # Reward for proper punctuation
            if text.count('.') + text.count('!') + text.count('?') > 0:
                score += 0.1
            
            # Penalize for excessive capitalization
            if sum(1 for c in text if c.isupper()) / len(text) > 0.3:
                score -= 0.3
            
            return max(0.0, min(1.0, score))
            
        except Exception as e:
            logger.error(f"Error calculating clarity score: {e}")
            return 0.5
    
    def _calculate_complexity_score(self, text: str) -> float:
        """Calculate text complexity score"""
        try:
            if not text:
                return 0.0
            
            words = text.split()
            if not words:
                return 0.0
            
            # Average word length
            avg_word_length = sum(len(word) for word in words) / len(words)
            
            # Sentence count
            sentences = nltk.sent_tokenize(text)
            avg_sentence_length = len(words) / len(sentences) if sentences else len(words)
            
            # Complexity formula (0-1 scale)
            complexity = (avg_word_length / 10) + (avg_sentence_length / 30)
            return min(1.0, complexity)
            
        except Exception as e:
            logger.error(f"Error calculating complexity score: {e}")
            return 0.5
    
    def _create_empty_analysis(self) -> Dict:
        """Create empty analysis for empty input"""
        return {
            'original_text': '',
            'intent': 'unknown',
            'intent_confidence': 0.0,
            'entities': [],
            'sentiment': 'neutral',
            'sentiment_score': 0.0,
            'confidence': 0.0,
            'communication_issues': [],
            'metadata': {},
            'cultural_context': {'language': 'en', 'communication_style': 'neutral'},
            'clarity_score': 0.0,
            'complexity_score': 0.0
        }
    
    def _create_error_analysis(self, text: str) -> Dict:
        """Create error analysis result"""
        return {
            'original_text': text,
            'intent': 'unknown',
            'intent_confidence': 0.0,
            'entities': [],
            'sentiment': 'neutral',
            'sentiment_score': 0.0,
            'confidence': 0.0,
            'communication_issues': [{'type': 'analysis_error', 'description': 'Error in message analysis', 'severity': 'low'}],
            'metadata': {},
            'cultural_context': {'language': 'en', 'communication_style': 'neutral'},
            'clarity_score': 0.3,
            'complexity_score': 0.3,
            'error': True
        }
    
    def get_response_suggestions(self, analysis: Dict) -> List[str]:
        """Generate response suggestions based on analysis"""
        try:
            suggestions = []
            intent = analysis.get('intent', 'unknown')
            sentiment = analysis.get('sentiment', 'neutral')
            issues = analysis.get('communication_issues', [])
            
            # Intent-based suggestions
            if intent == 'order_inquiry':
                suggestions.extend([
                    "Ask for order number or email address",
                    "Provide order tracking link",
                    "Explain order status options"
                ])
            elif intent == 'technical_support':
                suggestions.extend([
                    "Ask for specific error details",
                    "Suggest common troubleshooting steps",
                    "Provide relevant documentation links"
                ])
            
            # Sentiment-based suggestions
            if sentiment == 'negative':
                suggestions.insert(0, "Acknowledge frustration and show empathy")
                suggestions.append("Offer escalation to human agent if needed")
            
            # Communication issue-based suggestions
            for issue in issues:
                if issue['type'] == 'confusion_indicators':
                    suggestions.append("Use simpler language and provide step-by-step instructions")
                elif issue['type'] == 'escalation_requests':
                    suggestions.append("Prepare for human agent handoff")
            
            return suggestions[:5]  # Return top 5 suggestions
            
        except Exception as e:
            logger.error(f"Error generating response suggestions: {e}")
            return ["Provide helpful and clear response"]
    
    def assess_response_quality(self, user_input: str, bot_response: str) -> Dict:
        """Assess the quality of bot response given user input"""
        try:
            user_analysis = self.analyze_message(user_input)
            response_analysis = self.analyze_message(bot_response)
            
            quality_score = 1.0
            feedback = []
            
            # Check if response addresses user intent
            user_intent = user_analysis.get('intent')
            if user_intent != 'unknown':
                # This would need more sophisticated intent matching logic
                if user_intent not in bot_response.lower():
                    quality_score -= 0.2
                    feedback.append("Response may not address user's specific intent")
            
            # Check sentiment appropriateness
            user_sentiment = user_analysis.get('sentiment')
            if user_sentiment == 'negative':
                empathy_words = ['understand', 'sorry', 'apologize', 'help']
                if not any(word in bot_response.lower() for word in empathy_words):
                    quality_score -= 0.3
                    feedback.append("Response lacks empathy for negative user sentiment")
            
            # Check clarity
            response_clarity = response_analysis.get('clarity_score', 0.5)
            if response_clarity < 0.6:
                quality_score -= 0.2
                feedback.append("Response could be clearer")
            
            # Check for communication issues
            user_issues = user_analysis.get('communication_issues', [])
            critical_issues = [i for i in user_issues if i.get('severity') == 'critical']
            if critical_issues and 'agent' not in bot_response.lower():
                quality_score -= 0.4
                feedback.append("Critical user issues not properly addressed")
            
            return {
                'quality_score': max(0.0, quality_score),
                'feedback': feedback,
                'user_analysis': user_analysis,
                'response_analysis': response_analysis
            }
        except Exception as e:
            logger.error(f"Error assessing response quality: {e}")
            return {
                'quality_score': 0.5,
                'feedback': ['Unable to assess response quality'],
                'user_analysis': {},
                'response_analysis': {}
            }
    
    def _should_use_openai_analysis(self, analysis: Dict) -> bool:
        """
        Determine if OpenAI should be used for enhanced analysis
        Now uses hybrid manager for intelligent decision making
        """
        # Don't override high-confidence pattern matches
        intent_confidence = analysis.get('intent_confidence', 0)
        if intent_confidence >= 0.8:
            return False
        
        if not self.openai_service or not self.openai_service.is_enabled():
            return False
        
        if not self.hybrid_manager:
            # Fallback to simple logic if hybrid manager not available
            return (analysis.get('intent_confidence', 1.0) < 0.7 or 
                   analysis.get('intent') == 'unknown')
        
        # Use hybrid manager for intelligent decision
        return self.hybrid_manager.should_use_openai_for_intent(
            analysis.get('original_text', ''), 
            analysis
        )
    
    def _get_openai_analysis(self, text: str, context: Dict = None) -> Dict:
        """
        Get enhanced analysis from OpenAI
        """
        try:
            if not self.openai_service:
                return None
            
            return self.openai_service.analyze_intent(text, context)
        except Exception as e:
            logger.error(f"Error getting OpenAI analysis: {e}")
            return None
    
    def _merge_analysis_results(self, original_analysis: Dict, openai_analysis: Dict) -> Dict:
        """
        Merge original analysis with OpenAI analysis results
        """
        merged = original_analysis.copy()
        
        # Use OpenAI results if they have higher confidence
        if openai_analysis.get('confidence', 0) > original_analysis.get('intent_confidence', 0):
            merged['intent'] = openai_analysis.get('intent', original_analysis.get('intent'))
            merged['intent_confidence'] = openai_analysis.get('confidence', original_analysis.get('intent_confidence'))
            merged['analysis_source'] = 'openai'
            
            # Merge entities (handle list format)
            openai_entities = openai_analysis.get('entities', [])
            if openai_entities and isinstance(merged.get('entities'), list):
                merged['entities'].extend(openai_entities)
            elif openai_entities and isinstance(openai_entities, dict) and isinstance(merged.get('entities'), list):
                # Convert dict entities to list format if needed
                for entity_type, entity_value in openai_entities.items():
                    merged['entities'].append({
                        'type': entity_type,
                        'value': entity_value,
                        'source': 'openai'
                    })
            
            # Add OpenAI-specific data
            merged['openai_sentiment'] = openai_analysis.get('sentiment')
            merged['openai_urgency'] = openai_analysis.get('urgency')
        else:
            merged['analysis_source'] = 'pattern_matching'
        
        return merged
    
    def synchronize_with_scraped_content(self, web_scraper_service):
        """
        Synchronize NLP patterns with scraped website content to improve intent detection
        """
        try:
            # Get scraped content summary
            content_summary = web_scraper_service.get_cached_content_summary()
            
            if not content_summary.get('has_cached_content', False):
                logger.info("No cached web content available for synchronization")
                return
            
            # Get all scraped content
            all_content = web_scraper_service.get_all_cached_content()
            
            # Extract account-related terms from scraped content
            account_terms = set()
            service_terms = set()
            
            for content_item in all_content:
                text = content_item.get('content', '').lower()
                
                # Extract account-related terms
                account_matches = re.findall(r'\b(\w*account\w*|\w*savings\w*|\w*current\w*|\w*susu\w*|\w*salary\w*)\b', text)
                account_terms.update([term for term in account_matches if len(term) > 3])
                
                # Extract service-related terms
                service_matches = re.findall(r'\b(\w*bank\w*|\w*loan\w*|\w*credit\w*|\w*debit\w*|\w*transfer\w*)\b', text)
                service_terms.update([term for term in service_matches if len(term) > 3])
            
            # Update account_opening patterns with discovered terms
            if account_terms:
                additional_patterns = []
                for term in account_terms:
                    if term not in str(self.intent_patterns.get('account_opening', [])):
                        additional_patterns.append(term)
                
                if additional_patterns:
                    # Add new patterns to existing ones
                    current_patterns = self.intent_patterns.get('account_opening', [])
                    pattern_string = '|'.join(additional_patterns)
                    current_patterns.append(pattern_string)
                    self.intent_patterns['account_opening'] = current_patterns
                    
                    logger.info(f"Added {len(additional_patterns)} new account-related terms from scraped content")
            
            # Update product_info patterns with discovered service terms
            if service_terms:
                additional_patterns = []
                for term in service_terms:
                    if term not in str(self.intent_patterns.get('product_info', [])):
                        additional_patterns.append(term)
                
                if additional_patterns:
                    current_patterns = self.intent_patterns.get('product_info', [])
                    pattern_string = '|'.join(additional_patterns)
                    current_patterns.append(pattern_string)
                    self.intent_patterns['product_info'] = current_patterns
                    
                    logger.info(f"Added {len(additional_patterns)} new service-related terms from scraped content")
            
            logger.info("NLP service successfully synchronized with scraped content")
            
        except Exception as e:
            logger.error(f"Error synchronizing with scraped content: {e}")
    
    def get_scraped_content_insights(self, web_scraper_service) -> Dict:
        """
        Get insights about how scraped content can improve NLP performance
        """
        try:
            content_summary = web_scraper_service.get_cached_content_summary()
            
            if not content_summary.get('has_cached_content', False):
                return {"status": "no_content", "message": "No scraped content available"}
            
            all_content = web_scraper_service.get_all_cached_content()
            
            insights = {
                "total_pages": len(all_content),
                "account_mentions": 0,
                "service_mentions": 0,
                "unique_terms": set(),
                "suggested_patterns": []
            }
            
            for content_item in all_content:
                text = content_item.get('content', '').lower()
                
                # Count mentions
                insights["account_mentions"] += len(re.findall(r'\baccount\b', text))
                insights["service_mentions"] += len(re.findall(r'\b(loan|credit|debit|transfer|banking)\b', text))
                
                # Extract unique terms
                terms = re.findall(r'\b[a-zA-Z]{4,}\b', text)
                insights["unique_terms"].update(terms)
            
            insights["unique_terms"] = len(insights["unique_terms"])
            
            return insights
            
        except Exception as e:
            logger.error(f"Error getting scraped content insights: {e}")
            return {"status": "error", "message": str(e)}
