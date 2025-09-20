"""
API routes for the AI Customer Service Chatbot
Handles chat API, authentication, customer management, and data endpoints
"""

from flask import Blueprint, request, jsonify, session
from flask import current_app
import uuid
from datetime import datetime
import uuid

api_bp = Blueprint('api', __name__)

# Customer Management API Routes
@api_bp.route('/customers', methods=['POST'])
def create_customer():
    """Create a new customer"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = [
            'customer_type', 'id_type', 'id_number', 'country', 
            'email', 'mobile_phone', 'account_type', 'account_ownership', 
            'account_number', 'product_name', 'account_branch'
        ]
        
        missing_fields = [field for field in required_fields if not data.get(field)]
        if missing_fields:
            return jsonify({
                'error': 'Missing required fields',
                'missing_fields': missing_fields
            }), 400
        
        # Additional validation for individual customers
        if data['customer_type'] == 'individual':
            if not data.get('first_name') or not data.get('surname'):
                return jsonify({
                    'error': 'First name and surname are required for individual customers'
                }), 400
        
        # Additional validation for corporate customers
        if data['customer_type'] == 'corporate':
            if not data.get('company_name') or not data.get('company_number'):
                return jsonify({
                    'error': 'Company name and company number are required for corporate customers'
                }), 400
        
        customer_id = current_app.database_service.create_customer(data)
        
        if customer_id:
            return jsonify({
                'success': True,
                'customer_id': customer_id,
                'message': 'Customer created successfully'
            }), 201
        else:
            return jsonify({
                'error': 'Failed to create customer'
            }), 500
            
    except Exception as e:
        current_app.logger.error(f"Error creating customer: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@api_bp.route('/customers/<customer_id>', methods=['GET'])
def get_customer(customer_id):
    """Get customer by ID"""
    try:
        customer = current_app.database_service.get_customer_by_id(customer_id)
        
        if customer:
            # Convert date objects to strings for JSON serialization
            if customer.get('date_of_birth'):
                customer['date_of_birth'] = customer['date_of_birth'].isoformat()
            if customer.get('created_at'):
                customer['created_at'] = customer['created_at'].isoformat()
            if customer.get('updated_at'):
                customer['updated_at'] = customer['updated_at'].isoformat()
            
            return jsonify({
                'success': True,
                'customer': customer
            }), 200
        else:
            return jsonify({
                'error': 'Customer not found'
            }), 404
            
    except Exception as e:
        current_app.logger.error(f"Error getting customer: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@api_bp.route('/customers/search', methods=['POST'])
def search_customers():
    """Search customers based on criteria"""
    try:
        data = request.get_json() or {}
        
        customers = current_app.database_service.search_customers(data)
        
        # Convert date objects to strings for JSON serialization
        for customer in customers:
            if customer.get('date_of_birth'):
                customer['date_of_birth'] = customer['date_of_birth'].isoformat()
            if customer.get('created_at'):
                customer['created_at'] = customer['created_at'].isoformat()
            if customer.get('updated_at'):
                customer['updated_at'] = customer['updated_at'].isoformat()
        
        return jsonify({
            'success': True,
            'customers': customers,
            'count': len(customers)
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Error searching customers: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@api_bp.route('/customers/<customer_id>', methods=['PUT'])
def update_customer(customer_id):
    """Update customer information"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Remove sensitive fields that shouldn't be updated via API
        protected_fields = ['id', 'created_at']
        for field in protected_fields:
            data.pop(field, None)
        
        success = current_app.database_service.update_customer(customer_id, data)
        
        if success:
            return jsonify({
                'success': True,
                'message': 'Customer updated successfully'
            }), 200
        else:
            return jsonify({
                'error': 'Failed to update customer'
            }), 500
            
    except Exception as e:
        current_app.logger.error(f"Error updating customer: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@api_bp.route('/customers/account/<account_number>', methods=['GET'])
def get_customer_by_account(account_number):
    """Get customer by account number"""
    try:
        customer = current_app.database_service.get_customer_by_account_number(account_number)
        
        if customer:
            # Convert date objects to strings for JSON serialization
            if customer.get('date_of_birth'):
                customer['date_of_birth'] = customer['date_of_birth'].isoformat()
            if customer.get('created_at'):
                customer['created_at'] = customer['created_at'].isoformat()
            if customer.get('updated_at'):
                customer['updated_at'] = customer['updated_at'].isoformat()
            
            return jsonify({
                'success': True,
                'customer': customer
            }), 200
        else:
            return jsonify({
                'error': 'Customer not found'
            }), 404
            
    except Exception as e:
        current_app.logger.error(f"Error getting customer by account: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@api_bp.route('/customers/<customer_id>/summary', methods=['GET'])
def get_customer_summary(customer_id):
    """Get customer account summary"""
    try:
        summary = current_app.database_service.get_customer_account_summary(customer_id)
        
        if summary:
            return jsonify({
                'success': True,
                'summary': summary
            }), 200
        else:
            return jsonify({
                'error': 'Customer not found'
            }), 404
            
    except Exception as e:
        current_app.logger.error(f"Error getting customer summary: {e}")
        return jsonify({'error': 'Internal server error'}), 500

# Customer Authentication Routes
@api_bp.route('/authenticate', methods=['POST'])
def authenticate_customer():
    """Authenticate customer with account number and PIN"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
            
        account_number = data.get('account_number', '').strip()
        pin = data.get('pin', '').strip()
        
        if not account_number or not pin:
            return jsonify({'error': 'Account number and PIN are required'}), 400
        
        # Authenticate customer
        customer = current_app.database_service.authenticate_customer(account_number, pin)
        
        if customer:
            # Store customer info in session
            session['customer_id'] = customer['id']
            session['user_id'] = customer['id']  # For backward compatibility with chat
            session['authenticated'] = True
            session['account_number'] = customer['account_number']
            
            current_app.logger.info(f"Customer authenticated: {customer['account_number']}")
            
            return jsonify({
                'success': True,
                'message': 'Authentication successful',
                'customer': {
                    'id': customer['id'],
                    'name': customer['full_name'] or customer['company_name'],
                    'account_number': customer['account_number'],
                    'account_type': customer['account_type']
                }
            }), 200
        else:
            current_app.logger.warning(f"Failed authentication attempt: {account_number}")
            return jsonify({
                'error': 'Invalid account number or PIN'
            }), 401
            
    except Exception as e:
        current_app.logger.error(f"Error in customer authentication: {e}")
        return jsonify({'error': 'Authentication failed'}), 500

@api_bp.route('/logout', methods=['POST'])
def logout_customer():
    """Logout customer and clear session"""
    try:
        session.pop('customer_id', None)
        session.pop('authenticated', None)
        session.pop('account_number', None)
        
        return jsonify({
            'success': True,
            'message': 'Logged out successfully'
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Error in logout: {e}")
        return jsonify({'error': 'Logout failed'}), 500

@api_bp.route('/balance', methods=['GET'])
def get_account_balance():
    """Get authenticated customer's account balance"""
    try:
        customer_id = session.get('customer_id')
        authenticated = session.get('authenticated', False)
        
        if not customer_id or not authenticated:
            return jsonify({'error': 'Not authenticated'}), 401
        
        balance_info = current_app.database_service.get_customer_account_balance(customer_id)
        
        if balance_info:
            return jsonify({
                'success': True,
                'balance': balance_info
            }), 200
        else:
            return jsonify({
                'error': 'Unable to retrieve balance information'
            }), 404
            
    except Exception as e:
        current_app.logger.error(f"Error getting balance: {e}")
        return jsonify({'error': 'Failed to get balance'}), 500

@api_bp.route('/chat', methods=['POST'])
def chat():
    """Main chat endpoint that processes user messages"""
    current_app.logger.info("=== CHAT API CALLED ===")
    try:
        data = request.get_json()
        current_app.logger.info(f"Request data: {data}")
        
        if not data:
            current_app.logger.error("No data provided in request")
            return jsonify({'error': 'No data provided'}), 400
        
        user_message = data.get('message', '').strip()
        if not user_message:
            current_app.logger.error("Message is empty")
            return jsonify({'error': 'Message cannot be empty'}), 400
        
        conversation_id = data.get('conversation_id')
        customer_id = session.get('customer_id')
        user_id = customer_id or session.get('user_id')  # Support both customer and user sessions
        session_id = session.get('session_id')
        
        current_app.logger.info(f"Chat request - customer_id: {customer_id}, user_id: {user_id}, session_id: {session_id}, conversation_id: {conversation_id}, message: '{user_message}'")
        
        # Check if this is a request that should be allowed without authentication
        # (like asking for help with authentication, balance inquiries that will prompt for auth, etc.)
        unauthenticated_allowed_patterns = [
            r'help.*auth|auth.*help|help.*login|help.*authenticate',
            r'how.*authenticate|what.*pin|forgot.*pin|need.*help.*auth',
            r'greeting|hello|hi|hey|good morning|good afternoon',
            r'help|assist|support|can you help|what can you do',
            r'balance|show.*balance|check.*balance|account.*balance',
            r'what.*my.*balance|current.*balance|how.*much.*money'
        ]
        
        message_lower = user_message.lower()
        allow_without_auth = any(
            __import__('re').search(pattern, message_lower) 
            for pattern in unauthenticated_allowed_patterns
        )
        
        if not user_id and not allow_without_auth:
            current_app.logger.error("No customer_id or user_id in session - user not authenticated")
            return jsonify({'error': 'User not authenticated'}), 401
        
        # Create a temporary user_id for unauthenticated sessions to enable conversation
        if not user_id:
            user_id = f"guest_{session_id or 'anonymous'}"
            current_app.logger.info(f"Created temporary user_id for unauthenticated session: {user_id}")
        
        # Process the message through the chatbot service
        current_app.logger.info("Processing message through chatbot service...")
        response = current_app.chatbot_service.process_user_message(
            user_input=user_message,
            user_id=user_id,
            conversation_id=conversation_id,
            session_id=session_id
        )
        current_app.logger.info(f"Chatbot response: {response}")
        
        return jsonify(response)
    
    except Exception as e:
        current_app.logger.error(f"Error in chat endpoint: {e}")
        current_app.logger.exception("Full traceback:")
        return jsonify({
            'error': 'Internal server error',
            'message': 'I apologize, but I encountered an error. Please try again.'
        }), 500

@api_bp.route('/start_conversation', methods=['POST'])
def start_conversation():
    """Start a new conversation"""
    current_app.logger.info("=== START_CONVERSATION API CALLED ===")
    try:
        user_id = session.get('user_id')
        session_id = session.get('session_id')
        current_app.logger.info(f"Session data - user_id: {user_id}, session_id: {session_id}")
        
        # If no user_id in session, create a guest user
        if not user_id:
            current_app.logger.info("No user_id in session, creating guest user...")
            if not session_id:
                session['session_id'] = str(uuid.uuid4())
                session_id = session['session_id']
                current_app.logger.info(f"Created new session_id: {session_id}")
            
            guest_user = current_app.db_service.create_guest_user(session_id)
            current_app.logger.info(f"Guest user creation result: {guest_user}")
            
            if guest_user:
                session['user_id'] = guest_user['id']
                session['user_type'] = 'guest'
                user_id = guest_user['id']
                current_app.logger.info(f"Set session user_id: {user_id}")
            else:
                current_app.logger.error("Failed to create guest user")
                return jsonify({'error': 'Failed to create user session'}), 500
        
        current_app.logger.info(f"Creating conversation for user_id: {user_id}")
        conversation = current_app.db_service.create_conversation(user_id, session_id)
        current_app.logger.info(f"Conversation creation result: {conversation}")
        
        if conversation:
            current_app.logger.info("Conversation created successfully, returning success response")
            return jsonify({
                'success': True,
                'conversation_id': conversation['id']
            })
        else:
            current_app.logger.error("Failed to create conversation")
            return jsonify({'error': 'Failed to create conversation'}), 500
    
    except Exception as e:
        current_app.logger.error(f"Error starting conversation: {e}")
        return jsonify({'error': 'Failed to start conversation'}), 500

@api_bp.route('/end_conversation', methods=['POST'])
def end_conversation():
    """End a conversation and optionally provide satisfaction rating"""
    try:
        data = request.get_json()
        conversation_id = data.get('conversation_id')
        satisfaction_score = data.get('satisfaction_score')
        
        if not conversation_id:
            return jsonify({'error': 'Conversation ID required'}), 400
        
        success = current_app.chatbot_service.end_conversation(
            conversation_id, satisfaction_score
        )
        
        if success:
            return jsonify({'success': True, 'message': 'Conversation ended successfully'})
        else:
            return jsonify({'error': 'Failed to end conversation'}), 500
    
    except Exception as e:
        current_app.logger.error(f"Error ending conversation: {e}")
        return jsonify({'error': 'Failed to end conversation'}), 500

@api_bp.route('/conversation_history/<conversation_id>')
def get_conversation_history(conversation_id):
    """Get conversation message history"""
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'User not authenticated'}), 401
        
        # Verify user owns the conversation
        conversation = current_app.db_service.get_conversation(conversation_id)
        if not conversation or conversation['user_id'] != user_id:
            return jsonify({'error': 'Conversation not found or access denied'}), 404
        
        messages = current_app.chatbot_service.get_conversation_history(conversation_id)
        
        return jsonify({
            'success': True,
            'conversation': conversation,
            'messages': messages
        })
    
    except Exception as e:
        current_app.logger.error(f"Error getting conversation history: {e}")
        return jsonify({'error': 'Failed to get conversation history'}), 500

@api_bp.route('/user_conversations')
def get_user_conversations():
    """Get all conversations for the current user"""
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'User not authenticated'}), 401
        
        # This would be implemented in the database service
        conversations = []  # Placeholder
        
        return jsonify({
            'success': True,
            'conversations': conversations
        })
    
    except Exception as e:
        current_app.logger.error(f"Error getting user conversations: {e}")
        return jsonify({'error': 'Failed to get conversations'}), 500

@api_bp.route('/escalate', methods=['POST'])
def escalate_conversation():
    """Escalate conversation to human agent"""
    try:
        data = request.get_json()
        conversation_id = data.get('conversation_id')
        reason = data.get('reason', 'User requested escalation')
        
        if not conversation_id:
            return jsonify({'error': 'Conversation ID required'}), 400
        
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'User not authenticated'}), 401
        
        # Create support ticket
        ticket_data = {
            'user_id': user_id,
            'conversation_id': conversation_id,
            'subject': 'Manual Escalation Request',
            'description': f'User requested escalation. Reason: {reason}',
            'category': 'escalation',
            'priority': 'high',
            'escalation_reason': reason
        }
        
        ticket = current_app.db_service.create_support_ticket(ticket_data)
        
        if ticket:
            # Update conversation status
            current_app.db_service.update_conversation_status(conversation_id, 'escalated')
            
            return jsonify({
                'success': True,
                'message': 'Your conversation has been escalated to a human agent.',
                'ticket_number': ticket['ticket_number']
            })
        else:
            return jsonify({'error': 'Failed to create support ticket'}), 500
    
    except Exception as e:
        current_app.logger.error(f"Error escalating conversation: {e}")
        return jsonify({'error': 'Failed to escalate conversation'}), 500

@api_bp.route('/feedback', methods=['POST'])
def submit_feedback():
    """Submit feedback for a conversation or message"""
    try:
        data = request.get_json()
        
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'User not authenticated'}), 401
        
        feedback_data = {
            'user_id': user_id,
            'conversation_id': data.get('conversation_id'),
            'message_id': data.get('message_id'),
            'rating': int(data.get('rating', 3)),
            'comment': data.get('comment', ''),
            'feedback_type': data.get('feedback_type', 'response'),
            'communication_clarity': int(data.get('communication_clarity')) if data.get('communication_clarity') else None,
            'response_helpfulness': int(data.get('response_helpfulness')) if data.get('response_helpfulness') else None,
            'resolution_satisfaction': int(data.get('resolution_satisfaction')) if data.get('resolution_satisfaction') else None
        }
        
        result = current_app.db_service.save_feedback(feedback_data)
        
        if result:
            return jsonify({
                'success': True,
                'message': 'Thank you for your feedback!'
            })
        else:
            return jsonify({'error': 'Failed to save feedback'}), 500
    
    except Exception as e:
        current_app.logger.error(f"Error submitting feedback: {e}")
        return jsonify({'error': 'Failed to submit feedback'}), 500

@api_bp.route('/quick_reply', methods=['POST'])
def handle_quick_reply():
    """Handle quick reply button clicks"""
    try:
        data = request.get_json()
        quick_reply_text = data.get('text', '')
        conversation_id = data.get('conversation_id')
        
        if not quick_reply_text:
            return jsonify({'error': 'Quick reply text required'}), 400
        
        # Process as regular chat message
        user_id = session.get('user_id')
        session_id = session.get('session_id')
        
        if not user_id:
            return jsonify({'error': 'User not authenticated'}), 401
        
        response = current_app.chatbot_service.process_user_message(
            user_input=quick_reply_text,
            user_id=user_id,
            conversation_id=conversation_id,
            session_id=session_id
        )
        
        return jsonify(response)
    
    except Exception as e:
        current_app.logger.error(f"Error handling quick reply: {e}")
        return jsonify({'error': 'Failed to process quick reply'}), 500

@api_bp.route('/typing', methods=['POST'])
def handle_typing():
    """Handle typing indicators"""
    try:
        # This could be used for real-time typing indicators
        # For now, just acknowledge the request
        return jsonify({'success': True})
    
    except Exception as e:
        current_app.logger.error(f"Error handling typing: {e}")
        return jsonify({'error': 'Failed to handle typing indicator'}), 500

@api_bp.route('/search_kb', methods=['POST'])
def search_knowledge_base():
    """Search knowledge base for information"""
    try:
        data = request.get_json()
        query = data.get('query', '').strip()
        category = data.get('category')
        language = data.get('language', 'en')
        
        if not query:
            return jsonify({'error': 'Search query required'}), 400
        
        results = current_app.db_service.search_knowledge_base(
            query=query,
            category=category,
            language=language,
            limit=5
        )
        
        return jsonify({
            'success': True,
            'results': results,
            'query': query
        })
    
    except Exception as e:
        current_app.logger.error(f"Error searching knowledge base: {e}")
        return jsonify({'error': 'Failed to search knowledge base'}), 500

@api_bp.route('/user_preferences', methods=['GET', 'POST'])
def user_preferences():
    """Get or update user preferences"""
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'User not authenticated'}), 401
        
        if request.method == 'GET':
            # Get current preferences
            # This would be implemented in the database service
            preferences = {
                'language': 'en',
                'communication_style': 'casual',
                'preferred_contact_method': 'chat'
            }
            return jsonify({'success': True, 'preferences': preferences})
        
        else:  # POST - update preferences
            data = request.get_json()
            # Update user preferences in database
            # This would be implemented in the database service
            
            return jsonify({
                'success': True,
                'message': 'Preferences updated successfully'
            })
    
    except Exception as e:
        current_app.logger.error(f"Error handling user preferences: {e}")
        return jsonify({'error': 'Failed to handle user preferences'}), 500

@api_bp.route('/analytics/performance')
def get_performance_analytics():
    """Get performance analytics (admin only)"""
    try:
        user_type = session.get('user_type')
        if user_type != 'admin':
            return jsonify({'error': 'Access denied'}), 403
        
        days = request.args.get('days', 7, type=int)
        metrics = current_app.db_service.get_performance_metrics(days)
        
        return jsonify({
            'success': True,
            'metrics': metrics
        })
    
    except Exception as e:
        current_app.logger.error(f"Error getting performance analytics: {e}")
        return jsonify({'error': 'Failed to get analytics'}), 500

@api_bp.route('/analytics/communication_gaps')
def get_communication_gap_analytics():
    """Get communication gap analytics (admin only)"""
    try:
        user_type = session.get('user_type')
        if user_type != 'admin':
            return jsonify({'error': 'Access denied'}), 403
        
        days = request.args.get('days', 7, type=int)
        insights = current_app.db_service.get_communication_gap_insights(days)
        
        return jsonify({
            'success': True,
            'insights': insights
        })
    
    except Exception as e:
        current_app.logger.error(f"Error getting communication gap analytics: {e}")
        return jsonify({'error': 'Failed to get communication gap analytics'}), 500

@api_bp.route('/health')
def health_check():
    """Health check endpoint"""
    try:
        # Check database connection
        # Check AI services
        # Check other dependencies
        
        return jsonify({
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat(),
            'version': '1.0.0'
        })
    
    except Exception as e:
        current_app.logger.error(f"Health check failed: {e}")
        return jsonify({
            'status': 'unhealthy',
            'error': str(e),
            'timestamp': datetime.utcnow().isoformat()
        }), 500

@api_bp.route('/status')
def get_status():
    """Get system status and statistics"""
    try:
        # Get basic statistics
        stats = {
            'total_conversations_today': 0,  # Would be calculated from database
            'active_conversations': 0,
            'escalated_conversations_today': 0,
            'average_satisfaction_score': 0.0,
            'system_uptime': '99.9%'
        }
        
        return jsonify({
            'success': True,
            'status': stats
        })
    
    except Exception as e:
        current_app.logger.error(f"Error getting status: {e}")
        return jsonify({'error': 'Failed to get system status'}), 500

# Error handlers for API routes
@api_bp.errorhandler(400)
def bad_request(error):
    """Handle 400 errors for API"""
    return jsonify({'error': 'Bad request', 'message': str(error)}), 400

@api_bp.errorhandler(401)
def unauthorized(error):
    """Handle 401 errors for API"""
    return jsonify({'error': 'Unauthorized', 'message': 'Authentication required'}), 401

@api_bp.errorhandler(403)
def forbidden(error):
    """Handle 403 errors for API"""
    return jsonify({'error': 'Forbidden', 'message': 'Access denied'}), 403

@api_bp.errorhandler(404)
def not_found(error):
    """Handle 404 errors for API"""
    return jsonify({'error': 'Not found', 'message': 'Resource not found'}), 404

# Import Management API Routes
@api_bp.route('/import', methods=['POST'])
def import_excel_data():
    """Import data from Excel file"""
    try:
        # Check if file was uploaded
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        import_type = request.form.get('import_type', 'both')
        
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400
        
        # Validate file type
        if not file.filename.lower().endswith(('.xlsx', '.xls')):
            return jsonify({'success': False, 'error': 'Invalid file type. Please upload an Excel file.'}), 400
        
        # Import pandas and openpyxl
        try:
            import pandas as pd
            import openpyxl
            from io import BytesIO
        except ImportError as e:
            return jsonify({'success': False, 'error': f'Required library not installed: {str(e)}'}), 500
        
        try:
            # Read the Excel file
            file_content = BytesIO(file.read())
            
            results = {'success': True, 'summary': {}, 'errors': []}
            
            if import_type in ['customers', 'both']:
                try:
                    # Try to read customers sheet
                    df_customers = pd.read_excel(file_content, sheet_name='Customers')
                    customer_results = current_app.database_service.import_customers_from_dataframe(df_customers)
                    results['summary']['customers'] = customer_results
                except Exception as e:
                    results['errors'].append(f"Customer import error: {str(e)}")
            
            if import_type in ['accounts', 'both']:
                try:
                    # Reset file pointer
                    file_content.seek(0)
                    # Try to read accounts sheet
                    df_accounts = pd.read_excel(file_content, sheet_name='Accounts')
                    account_results = current_app.database_service.import_accounts_from_dataframe(df_accounts)
                    results['summary']['accounts'] = account_results
                except Exception as e:
                    results['errors'].append(f"Account import error: {str(e)}")
            
            if not results['summary'] and results['errors']:
                return jsonify({'success': False, 'error': '; '.join(results['errors'])}), 400
            
            return jsonify(results)
            
        except Exception as e:
            current_app.logger.error(f"Excel import error: {str(e)}")
            return jsonify({'success': False, 'error': f'Failed to process Excel file: {str(e)}'}), 400
            
    except Exception as e:
        current_app.logger.error(f"Import API error: {str(e)}")
        return jsonify({'success': False, 'error': 'Failed to import data'}), 500

@api_bp.route('/template/<template_type>')
def download_template(template_type):
    """Download Excel templates"""
    try:
        import pandas as pd
        from io import BytesIO
        from flask import send_file
        
        if template_type == 'customers':
            # Customer template columns
            columns = [
                'customer_type', 'title', 'first_name', 'middle_name', 'surname',
                'company_name', 'company_number', 'gender', 'date_of_birth',
                'id_type', 'id_number', 'home_address', 'postal_address',
                'country', 'email', 'mobile_phone'
            ]
            
            # Sample data
            sample_data = [{
                'customer_type': 'individual',
                'title': 'Mr',
                'first_name': 'John',
                'middle_name': 'Kwame',
                'surname': 'Doe',
                'company_name': '',
                'company_number': '',
                'gender': 'male',
                'date_of_birth': '1990-01-15',
                'id_type': 'ghana_card',
                'id_number': 'GHA-123456789-0',
                'home_address': '123 Main St, Accra',
                'postal_address': 'P.O. Box 123, Accra',
                'country': 'Ghana',
                'email': 'john.doe@example.com',
                'mobile_phone': '+233201234567'
            }]
            
        elif template_type == 'accounts':
            # Account template columns
            columns = [
                'customer_id', 'account_number', 'account_title', 'category',
                'account_officer', 'alternative_account_id', 'online_balance',
                'inactive_marker', 'co_code', 'sms_subscribe', 'product_name',
                'account_branch', 'account_currency'
            ]
            
            # Sample data
            sample_data = [{
                'customer_id': 'Enter customer ID from database',
                'account_number': 'ACC001234567',
                'account_title': 'John Doe Savings Account',
                'category': 'SAVINGS',
                'account_officer': 'AO001',
                'alternative_account_id': 'ALT001',
                'online_balance': '1500.00',
                'inactive_marker': 'N',
                'co_code': 'GH01',
                'sms_subscribe': 'Y',
                'product_name': 'Personal Savings',
                'account_branch': 'Head Office',
                'account_currency': 'GHS'
            }]
            
        else:
            return jsonify({'error': 'Invalid template type'}), 400
        
        # Create DataFrame
        df = pd.DataFrame([dict(zip(columns, [''] * len(columns)))] + sample_data)
        
        # Create Excel file in memory
        output = BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name=template_type.capitalize(), index=False)
            
            # Get workbook and worksheet
            workbook = writer.book
            worksheet = writer.sheets[template_type.capitalize()]
            
            # Adjust column widths
            for column in worksheet.columns:
                max_length = 0
                column_letter = column[0].column_letter
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)
                worksheet.column_dimensions[column_letter].width = adjusted_width
        
        output.seek(0)
        
        return send_file(
            output,
            as_attachment=True,
            download_name=f'{template_type}_template.xlsx',
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        
    except Exception as e:
        current_app.logger.error(f"Template download error: {str(e)}")
        return jsonify({'error': 'Failed to generate template'}), 500

@api_bp.route('/statistics')
def get_statistics():
    """Get database statistics"""
    try:
        stats = current_app.database_service.get_statistics()
        return jsonify({
            'success': True,
            'customers': stats.get('customers', 0),
            'accounts': stats.get('accounts', 0)
        })
    except Exception as e:
        current_app.logger.error(f"Statistics error: {str(e)}")
        return jsonify({'success': False, 'error': 'Failed to get statistics'}), 500


# Analytics API Routes
@api_bp.route('/analytics/dashboard')
def get_analytics_dashboard():
    """Get comprehensive analytics dashboard"""
    try:
        from app.services.analytics_service import AnalyticsService
        analytics_service = AnalyticsService()
        dashboard_data = analytics_service.get_comprehensive_dashboard()
        
        if dashboard_data:
            return jsonify({'success': True, 'data': dashboard_data})
        else:
            return jsonify({'success': False, 'error': 'Failed to generate dashboard'}), 500
            
    except Exception as e:
        current_app.logger.error(f"Analytics dashboard error: {str(e)}")
        return jsonify({'success': False, 'error': 'Failed to load analytics'}), 500

@api_bp.route('/analytics/demographics')
def get_customer_demographics():
    """Get customer demographics analysis"""
    try:
        from app.services.analytics_service import AnalyticsService
        analytics_service = AnalyticsService()
        demographics = analytics_service.get_customer_demographics()
        
        return jsonify({'success': True, 'data': demographics})
        
    except Exception as e:
        current_app.logger.error(f"Demographics analysis error: {str(e)}")
        return jsonify({'success': False, 'error': 'Failed to analyze demographics'}), 500

@api_bp.route('/analytics/accounts')
def get_account_analytics():
    """Get account analytics"""
    try:
        from app.services.analytics_service import AnalyticsService
        analytics_service = AnalyticsService()
        account_analytics = analytics_service.get_account_analytics()
        
        return jsonify({'success': True, 'data': account_analytics})
        
    except Exception as e:
        current_app.logger.error(f"Account analytics error: {str(e)}")
        return jsonify({'success': False, 'error': 'Failed to analyze accounts'}), 500

@api_bp.route('/analytics/conversations')
def get_conversation_analytics():
    """Get conversation analytics"""
    try:
        from app.services.analytics_service import AnalyticsService
        analytics_service = AnalyticsService()
        days = int(request.args.get('days', 30))
        conversation_analytics = analytics_service.get_conversation_analytics(days)
        
        return jsonify({'success': True, 'data': conversation_analytics})
        
    except Exception as e:
        current_app.logger.error(f"Conversation analytics error: {str(e)}")
        return jsonify({'success': False, 'error': 'Failed to analyze conversations'}), 500

@api_bp.route('/analytics/behavior')
def get_behavior_insights():
    """Get customer behavior insights"""
    try:
        from app.services.analytics_service import AnalyticsService
        analytics_service = AnalyticsService()
        behavior_insights = analytics_service.get_customer_behavior_insights()
        
        return jsonify({'success': True, 'data': behavior_insights})
        
    except Exception as e:
        current_app.logger.error(f"Behavior insights error: {str(e)}")
        return jsonify({'success': False, 'error': 'Failed to analyze behavior'}), 500

@api_bp.route('/analytics/financial')
def get_financial_insights():
    """Get financial insights"""
    try:
        from app.services.analytics_service import AnalyticsService
        analytics_service = AnalyticsService()
        financial_insights = analytics_service.get_financial_insights()
        
        return jsonify({'success': True, 'data': financial_insights})
        
    except Exception as e:
        current_app.logger.error(f"Financial insights error: {str(e)}")
        return jsonify({'success': False, 'error': 'Failed to analyze financials'}), 500

@api_bp.route('/analytics/customer/<customer_id>')
def get_customer_insights(customer_id):
    """Get detailed insights for a specific customer"""
    try:
        from app.services.analytics_service import AnalyticsService
        analytics_service = AnalyticsService()
        customer_insights = analytics_service.generate_customer_insights(customer_id)
        
        if 'error' in customer_insights:
            return jsonify({'success': False, 'error': customer_insights['error']}), 404
        
        return jsonify({'success': True, 'data': customer_insights})
        
    except Exception as e:
        current_app.logger.error(f"Customer insights error: {str(e)}")
        return jsonify({'success': False, 'error': 'Failed to generate customer insights'}), 500


@api_bp.errorhandler(500)
def server_error(error):
    """Handle 500 errors for API"""
    current_app.logger.error(f"API server error: {error}")
    return jsonify({'error': 'Internal server error', 'message': 'Please try again later'}), 500

# Before request handler to log API requests
@api_bp.before_request
def log_api_request():
    """Log all API requests"""
    current_app.logger.info(f"API Request: {request.method} {request.path} from {request.remote_addr}")

# After request handler to add CORS headers if needed
@api_bp.after_request
def add_cors_headers(response):
    """Add CORS headers if needed"""
    # Only add CORS headers if specifically configured
    if current_app.config.get('ENABLE_CORS', False):
        response.headers['Access-Control-Allow-Origin'] = '*'
        response.headers['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
        response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
    
    return response
