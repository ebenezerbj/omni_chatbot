"""
Main routes for the AI Customer Service Chatbot
Handles web interface and chat functionality
"""

from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
from flask import current_app
import uuid
from datetime import datetime

main_bp = Blueprint('main', __name__)

@main_bp.route('/customers')
@main_bp.route('/customer_management')
def customer_management():
    """Customer management interface"""
    try:
        return render_template('customer_management.html')
    except Exception as e:
        current_app.logger.error(f"Error loading customer management: {e}")
        return render_template('error.html', 
                             error="Failed to load customer management interface."), 500

@main_bp.route('/')
def index():
    """Main chat interface"""
    try:
        # Generate session ID for guest users
        if 'session_id' not in session:
            session['session_id'] = str(uuid.uuid4())
            current_app.logger.info(f"Generated new session_id: {session['session_id']}")
        
        # Check if user is logged in
        user_id = session.get('user_id')
        current_app.logger.info(f"Current user_id from session: {user_id}")
        
        if not user_id:
            # Create guest user
            current_app.logger.info(f"Creating guest user for session: {session['session_id']}")
            guest_user = current_app.db_service.create_guest_user(session['session_id'])
            current_app.logger.info(f"Guest user creation result: {guest_user}")
            
            if guest_user:
                session['user_id'] = guest_user['id']
                session['user_type'] = 'guest'
                current_app.logger.info(f"Set session user_id: {guest_user['id']}")
            else:
                current_app.logger.error("Failed to create guest user")
        
        current_app.logger.info(f"Final session data: user_id={session.get('user_id')}, user_type={session.get('user_type')}")
        
        return render_template('chat.html', 
                             session_id=session['session_id'],
                             user_type=session.get('user_type', 'guest'))
    
    except Exception as e:
        current_app.logger.error(f"Error in index route: {e}")
        return render_template('error.html', 
                             error="Failed to load chat interface. Please try again."), 500

@main_bp.route('/about')
def about():
    """About page explaining the chatbot and communication gap solutions"""
    return render_template('about.html')

@main_bp.route('/features')
def features():
    """Features page highlighting AI capabilities"""
    return render_template('features.html')

@main_bp.route('/contact')
def contact():
    """Contact page for human support"""
    return render_template('contact.html')

@main_bp.route('/privacy')
def privacy():
    """Privacy policy page"""
    return render_template('privacy.html')

@main_bp.route('/terms')
def terms():
    """Terms of service page"""
    return render_template('terms.html')

@main_bp.route('/demo')
def demo():
    """Demo page with sample conversations"""
    sample_conversations = [
        {
            'title': 'Order Inquiry',
            'messages': [
                {'type': 'user', 'content': 'I want to check my order status'},
                {'type': 'bot', 'content': 'I\'d be happy to help you check your order status! Could you please provide your order number or the email address associated with your order?'},
                {'type': 'user', 'content': 'My order number is ORD123456'},
                {'type': 'bot', 'content': 'Thank you! Let me look up order ORD123456 for you. Your order was shipped yesterday and is currently in transit. You should receive it within 2-3 business days. Would you like me to provide the tracking number?'}
            ]
        },
        {
            'title': 'Technical Support',
            'messages': [
                {'type': 'user', 'content': 'The website is not loading properly'},
                {'type': 'bot', 'content': 'I\'m sorry to hear you\'re experiencing issues with our website. Let me help you troubleshoot this. Could you tell me which browser you\'re using and if you\'re seeing any specific error messages?'},
                {'type': 'user', 'content': 'I\'m using Chrome and it just shows a blank page'},
                {'type': 'bot', 'content': 'Thank you for that information. This sounds like a browser cache issue. Let\'s try clearing your browser cache and cookies. Here are the steps: 1) Press Ctrl+Shift+Delete, 2) Select "All time" for the time range, 3) Check "Cached images and files" and "Cookies", 4) Click "Clear data". Then try refreshing the page. Does this help?'}
            ]
        }
    ]
    
    return render_template('demo.html', conversations=sample_conversations)

@main_bp.route('/login')
def login():
    """Login page"""
    return render_template('auth/login.html')

@main_bp.route('/register')
def register():
    """Registration page"""
    return render_template('auth/register.html')

@main_bp.route('/dashboard')
def dashboard():
    """User dashboard for registered users"""
    user_id = session.get('user_id')
    user_type = session.get('user_type', 'guest')
    
    if not user_id or user_type == 'guest':
        return redirect(url_for('main.login'))
    
    try:
        # Get user's conversation history
        # This would be implemented in the database service
        conversations = []  # Placeholder
        
        # Get user's support tickets
        tickets = []  # Placeholder
        
        return render_template('dashboard.html', 
                             conversations=conversations,
                             tickets=tickets,
                             user_type=user_type)
    
    except Exception as e:
        current_app.logger.error(f"Error in dashboard route: {e}")
        return render_template('error.html', 
                             error="Failed to load dashboard. Please try again."), 500

@main_bp.route('/feedback/<conversation_id>')
def feedback(conversation_id):
    """Feedback form for completed conversations"""
    try:
        conversation = current_app.db_service.get_conversation(conversation_id)
        if not conversation:
            return render_template('error.html', 
                                 error="Conversation not found."), 404
        
        return render_template('feedback.html', conversation=conversation)
    
    except Exception as e:
        current_app.logger.error(f"Error in feedback route: {e}")
        return render_template('error.html', 
                             error="Failed to load feedback form."), 500

@main_bp.route('/submit_feedback', methods=['POST'])
def submit_feedback():
    """Submit feedback for a conversation"""
    try:
        data = request.get_json() if request.is_json else request.form
        
        feedback_data = {
            'user_id': session.get('user_id'),
            'conversation_id': data.get('conversation_id'),
            'rating': int(data.get('rating', 3)),
            'comment': data.get('comment', ''),
            'feedback_type': data.get('feedback_type', 'overall_experience'),
            'communication_clarity': int(data.get('communication_clarity', 3)) if data.get('communication_clarity') else None,
            'response_helpfulness': int(data.get('response_helpfulness', 3)) if data.get('response_helpfulness') else None,
            'resolution_satisfaction': int(data.get('resolution_satisfaction', 3)) if data.get('resolution_satisfaction') else None
        }
        
        result = current_app.db_service.save_feedback(feedback_data)
        
        if result:
            if request.is_json:
                return jsonify({'success': True, 'message': 'Thank you for your feedback!'})
            else:
                return render_template('feedback_success.html')
        else:
            if request.is_json:
                return jsonify({'success': False, 'message': 'Failed to save feedback'}), 500
            else:
                return render_template('error.html', 
                                     error="Failed to save feedback. Please try again."), 500
    
    except Exception as e:
        current_app.logger.error(f"Error submitting feedback: {e}")
        if request.is_json:
            return jsonify({'success': False, 'message': 'Error processing feedback'}), 500
        else:
            return render_template('error.html', 
                                 error="Error processing feedback. Please try again."), 500

@main_bp.route('/conversation_history/<conversation_id>')
def conversation_history(conversation_id):
    """View conversation history"""
    try:
        user_id = session.get('user_id')
        if not user_id:
            return redirect(url_for('main.login'))
        
        conversation = current_app.db_service.get_conversation(conversation_id)
        if not conversation or conversation['user_id'] != user_id:
            return render_template('error.html', 
                                 error="Conversation not found or access denied."), 404
        
        messages = current_app.db_service.get_conversation_messages(conversation_id)
        
        return render_template('conversation_history.html', 
                             conversation=conversation,
                             messages=messages)
    
    except Exception as e:
        current_app.logger.error(f"Error in conversation history route: {e}")
        return render_template('error.html', 
                             error="Failed to load conversation history."), 500

@main_bp.route('/help')
def help_page():
    """Help and FAQ page"""
    faqs = [
        {
            'question': 'How does the AI chatbot work?',
            'answer': 'Our AI chatbot uses advanced natural language processing to understand your questions and provide helpful responses. It can assist with orders, account issues, technical support, and general inquiries.'
        },
        {
            'question': 'What if the chatbot cannot help me?',
            'answer': 'If our AI chatbot is unable to resolve your issue, it will automatically escalate your conversation to a human customer service representative who can provide personalized assistance.'
        },
        {
            'question': 'Is my conversation private and secure?',
            'answer': 'Yes, all conversations are encrypted and stored securely. We do not share your personal information with third parties without your consent.'
        },
        {
            'question': 'Can I access my previous conversations?',
            'answer': 'Registered users can access their conversation history through the dashboard. Guest users\' conversations are not permanently stored for privacy reasons.'
        },
        {
            'question': 'How can I provide feedback?',
            'answer': 'After each conversation, you\'ll have the opportunity to rate the experience and provide feedback. This helps us improve our AI chatbot\'s performance.'
        }
    ]
    
    return render_template('help.html', faqs=faqs)

@main_bp.route('/analytics')
@main_bp.route('/analytics_dashboard')
def analytics():
    """Analytics dashboard page"""
    return render_template('analytics_dashboard.html')

@main_bp.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('error.html', 
                         error="Page not found.",
                         error_code=404), 404

@main_bp.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    current_app.logger.error(f"Server error: {error}")
    return render_template('error.html', 
                         error="Internal server error. Please try again later.",
                         error_code=500), 500

# Context processor to make common data available to all templates
@main_bp.context_processor
def inject_common_data():
    """Inject common data into all templates"""
    return {
        'user_type': session.get('user_type', 'guest'),
        'user_id': session.get('user_id'),
        'session_id': session.get('session_id'),
        'current_year': datetime.now().year
    }
