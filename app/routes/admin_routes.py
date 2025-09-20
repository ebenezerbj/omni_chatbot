"""
Admin routes for the AI Customer Service Chatbot
Handles administrative functions and management interfaces
"""

from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for, flash
from flask import current_app
from datetime import datetime, timedelta
import json
from app.services.bank_knowledge_service import BankKnowledgeService
from app.services.website_config_service import WebsiteConfigService

admin_bp = Blueprint('admin', __name__)

# Admin authentication decorator
def admin_required(f):
    """Decorator to ensure user is admin"""
    def decorated_function(*args, **kwargs):
        user_type = session.get('user_type')
        if user_type != 'admin':
            if request.is_json:
                return jsonify({'error': 'Access denied'}), 403
            else:
                return redirect(url_for('admin.admin_login'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

@admin_bp.route('/login', methods=['GET', 'POST'])
def admin_login():
    """Simple admin login"""
    if request.method == 'POST':
        data = request.get_json() if request.is_json else request.form
        password = data.get('password', '')
        
        # Simple password check - in production, use proper authentication
        if password == 'admin123':  # Change this to your desired password
            session['user_type'] = 'admin'
            session['is_admin'] = True
            
            if request.is_json:
                return jsonify({'success': True, 'message': 'Admin login successful'})
            else:
                flash('Admin login successful', 'success')
                return redirect(url_for('admin.dashboard'))
        else:
            if request.is_json:
                return jsonify({'success': False, 'error': 'Invalid password'}), 401
            else:
                flash('Invalid admin password', 'error')
    
    return render_template('admin/login.html')

@admin_bp.route('/logout')
def admin_logout():
    """Admin logout"""
    session.pop('user_type', None)
    session.pop('is_admin', None)
    flash('Logged out successfully', 'info')
    return redirect(url_for('main.index'))

@admin_bp.route('/dashboard')
@admin_required
def dashboard():
    """Admin dashboard with overview metrics"""
    try:
        # Get performance metrics
        metrics = current_app.db_service.get_performance_metrics(days=7)
        
        # Get communication gap insights
        insights = current_app.db_service.get_communication_gap_insights(days=7)
        
        # Get recent analytics
        # This would fetch recent analytics data
        analytics_data = {
            'conversations_today': 0,
            'escalations_today': 0,
            'avg_satisfaction': 0.0,
            'response_time': 0.0
        }
        
        return render_template('admin/dashboard.html', 
                             metrics=metrics,
                             insights=insights,
                             analytics=analytics_data)
    
    except Exception as e:
        current_app.logger.error(f"Error in admin dashboard: {e}")
        return render_template('admin/error.html', 
                             error="Failed to load admin dashboard"), 500

@admin_bp.route('/conversations')
@admin_required
def conversations():
    """View and manage conversations"""
    try:
        page = request.args.get('page', 1, type=int)
        status = request.args.get('status', 'all')
        
        # Get conversations from database (paginated)
        # This would be implemented in the database service
        conversations_data = {
            'conversations': [],
            'total': 0,
            'pages': 1,
            'current_page': page
        }
        
        return render_template('admin/conversations.html', 
                             conversations=conversations_data,
                             status_filter=status)
    
    except Exception as e:
        current_app.logger.error(f"Error in admin conversations: {e}")
        return render_template('admin/error.html', 
                             error="Failed to load conversations"), 500

@admin_bp.route('/conversation/<conversation_id>')
@admin_required
def view_conversation(conversation_id):
    """View detailed conversation"""
    try:
        conversation = current_app.db_service.get_conversation(conversation_id)
        if not conversation:
            return render_template('admin/error.html', 
                                 error="Conversation not found"), 404
        
        messages = current_app.db_service.get_conversation_messages(conversation_id)
        
        # Get conversation analysis
        analysis = {
            'communication_issues': conversation.get('communication_gaps', []),
            'sentiment_trend': [],  # Would calculate from messages
            'resolution_status': conversation['status']
        }
        
        return render_template('admin/conversation_detail.html',
                             conversation=conversation,
                             messages=messages,
                             analysis=analysis)
    
    except Exception as e:
        current_app.logger.error(f"Error viewing conversation: {e}")
        return render_template('admin/error.html', 
                             error="Failed to load conversation details"), 500

@admin_bp.route('/knowledge_base')
@admin_required
def knowledge_base():
    """Manage knowledge base entries"""
    try:
        # Get knowledge base entries
        # This would be implemented in the database service
        kb_entries = []
        
        return render_template('admin/knowledge_base.html', 
                             entries=kb_entries)
    
    except Exception as e:
        current_app.logger.error(f"Error in knowledge base admin: {e}")
        return render_template('admin/error.html', 
                             error="Failed to load knowledge base"), 500

@admin_bp.route('/knowledge_base/add', methods=['GET', 'POST'])
@admin_required
def add_knowledge_base():
    """Add new knowledge base entry"""
    if request.method == 'POST':
        try:
            data = request.get_json() if request.is_json else request.form
            
            kb_data = {
                'title': data.get('title'),
                'content': data.get('content'),
                'category': data.get('category'),
                'keywords': data.get('keywords', '').split(',') if data.get('keywords') else [],
                'intents': data.get('intents', '').split(',') if data.get('intents') else [],
                'language': data.get('language', 'en'),
                'created_by': session.get('user_id')
            }
            
            result = current_app.db_service.add_knowledge_base_entry(kb_data)
            
            if result:
                if request.is_json:
                    return jsonify({'success': True, 'message': 'Knowledge base entry added'})
                else:
                    return redirect(url_for('admin.knowledge_base'))
            else:
                if request.is_json:
                    return jsonify({'success': False, 'message': 'Failed to add entry'}), 500
                else:
                    return render_template('admin/add_knowledge_base.html', 
                                         error="Failed to add entry")
        
        except Exception as e:
            current_app.logger.error(f"Error adding knowledge base entry: {e}")
            if request.is_json:
                return jsonify({'success': False, 'message': 'Error adding entry'}), 500
            else:
                return render_template('admin/add_knowledge_base.html', 
                                     error="Error adding entry")
    
    return render_template('admin/add_knowledge_base.html')

@admin_bp.route('/support_tickets')
@admin_required
def support_tickets():
    """View and manage support tickets"""
    try:
        page = request.args.get('page', 1, type=int)
        status = request.args.get('status', 'all')
        priority = request.args.get('priority', 'all')
        
        # Get support tickets from database (paginated)
        # This would be implemented in the database service
        tickets_data = {
            'tickets': [],
            'total': 0,
            'pages': 1,
            'current_page': page
        }
        
        return render_template('admin/support_tickets.html',
                             tickets=tickets_data,
                             status_filter=status,
                             priority_filter=priority)
    
    except Exception as e:
        current_app.logger.error(f"Error in support tickets admin: {e}")
        return render_template('admin/error.html', 
                             error="Failed to load support tickets"), 500

@admin_bp.route('/analytics')
@admin_required
def analytics():
    """Advanced analytics dashboard"""
    try:
        days = request.args.get('days', 30, type=int)
        
        # Get comprehensive analytics
        performance_metrics = current_app.db_service.get_performance_metrics(days)
        communication_insights = current_app.db_service.get_communication_gap_insights(days)
        
        # Prepare data for charts
        analytics_data = {
            'performance': performance_metrics,
            'communication_gaps': communication_insights,
            'time_period': days,
            'charts': {
                'conversations_trend': [],  # Would generate from database
                'satisfaction_trend': [],
                'escalation_reasons': [],
                'response_times': []
            }
        }
        
        return render_template('admin/analytics.html', 
                             analytics=analytics_data)
    
    except Exception as e:
        current_app.logger.error(f"Error in admin analytics: {e}")
        return render_template('admin/error.html', 
                             error="Failed to load analytics"), 500

@admin_bp.route('/users')
@admin_required
def users():
    """Manage users"""
    try:
        page = request.args.get('page', 1, type=int)
        user_type = request.args.get('type', 'all')
        
        # Get users from database (paginated)
        # This would be implemented in the database service
        users_data = {
            'users': [],
            'total': 0,
            'pages': 1,
            'current_page': page
        }
        
        return render_template('admin/users.html',
                             users=users_data,
                             type_filter=user_type)
    
    except Exception as e:
        current_app.logger.error(f"Error in users admin: {e}")
        return render_template('admin/error.html', 
                             error="Failed to load users"), 500

@admin_bp.route('/settings')
@admin_required
def settings():
    """System settings"""
    try:
        # Get current system settings
        settings_data = {
            'chatbot_settings': {
                'max_conversation_history': current_app.config.get('MAX_CONVERSATION_HISTORY', 50),
                'response_timeout': current_app.config.get('RESPONSE_TIMEOUT', 30),
                'escalation_threshold': current_app.config.get('ESCALATION_THRESHOLD', 3),
                'satisfaction_threshold': current_app.config.get('SATISFACTION_THRESHOLD', 3.0)
            },
            'ai_settings': {
                'openai_enabled': bool(current_app.config.get('OPENAI_API_KEY')),
                'hugging_face_enabled': bool(current_app.config.get('HUGGING_FACE_API_KEY')),
                'default_language': current_app.config.get('DEFAULT_LANGUAGE', 'en'),
                'supported_languages': current_app.config.get('SUPPORTED_LANGUAGES', ['en'])
            },
            'system_settings': {
                'debug_mode': current_app.config.get('DEBUG', False),
                'log_level': current_app.config.get('LOG_LEVEL', 'INFO'),
                'rate_limiting': current_app.config.get('RATELIMIT_DEFAULT', '100 per hour')
            }
        }
        
        return render_template('admin/settings.html', 
                             settings=settings_data)
    
    except Exception as e:
        current_app.logger.error(f"Error in admin settings: {e}")
        return render_template('admin/error.html', 
                             error="Failed to load settings"), 500

@admin_bp.route('/update_settings', methods=['POST'])
@admin_required
def update_settings():
    """Update system settings"""
    try:
        data = request.get_json() if request.is_json else request.form
        
        # Update settings (this would typically update a configuration file or database)
        # For now, just acknowledge the request
        
        if request.is_json:
            return jsonify({'success': True, 'message': 'Settings updated successfully'})
        else:
            return redirect(url_for('admin.settings'))
    
    except Exception as e:
        current_app.logger.error(f"Error updating settings: {e}")
        if request.is_json:
            return jsonify({'success': False, 'message': 'Failed to update settings'}), 500
        else:
            return render_template('admin/settings.html', 
                                 error="Failed to update settings")

@admin_bp.route('/export_data')
@admin_required
def export_data():
    """Export system data"""
    try:
        export_type = request.args.get('type', 'conversations')
        format_type = request.args.get('format', 'csv')
        date_from = request.args.get('from')
        date_to = request.args.get('to')
        
        # This would implement data export functionality
        # For now, return a placeholder response
        
        return jsonify({
            'success': True,
            'message': f'Export of {export_type} data initiated',
            'download_url': '/admin/download/export_file.csv'  # Placeholder
        })
    
    except Exception as e:
        current_app.logger.error(f"Error exporting data: {e}")
        return jsonify({'success': False, 'message': 'Export failed'}), 500

@admin_bp.route('/system_logs')
@admin_required
def system_logs():
    """View system logs"""
    try:
        page = request.args.get('page', 1, type=int)
        level = request.args.get('level', 'all')
        
        # Read log files (this would implement log reading functionality)
        logs_data = {
            'logs': [],  # Placeholder
            'total': 0,
            'pages': 1,
            'current_page': page
        }
        
        return render_template('admin/system_logs.html',
                             logs=logs_data,
                             level_filter=level)
    
    except Exception as e:
        current_app.logger.error(f"Error viewing system logs: {e}")
        return render_template('admin/error.html', 
                             error="Failed to load system logs"), 500

# API endpoints for admin operations
@admin_bp.route('/api/conversation/<conversation_id>/escalate', methods=['POST'])
@admin_required
def escalate_conversation_admin(conversation_id):
    """Manually escalate a conversation (admin)"""
    try:
        data = request.get_json()
        agent_id = data.get('agent_id')
        priority = data.get('priority', 'medium')
        notes = data.get('notes', '')
        
        # Update conversation and create ticket
        # This would be implemented in the database service
        
        return jsonify({
            'success': True,
            'message': 'Conversation escalated successfully'
        })
    
    except Exception as e:
        current_app.logger.error(f"Error in admin escalation: {e}")
        return jsonify({'success': False, 'message': 'Escalation failed'}), 500

@admin_bp.route('/api/ticket/<ticket_id>/assign', methods=['POST'])
@admin_required
def assign_ticket(ticket_id):
    """Assign ticket to agent"""
    try:
        data = request.get_json()
        agent_id = data.get('agent_id')
        
        # Assign ticket in database
        # This would be implemented in the database service
        
        return jsonify({
            'success': True,
            'message': 'Ticket assigned successfully'
        })
    
    except Exception as e:
        current_app.logger.error(f"Error assigning ticket: {e}")
        return jsonify({'success': False, 'message': 'Assignment failed'}), 500

@admin_bp.route('/api/knowledge_base/<kb_id>/toggle', methods=['POST'])
@admin_required
def toggle_knowledge_base_entry(kb_id):
    """Toggle knowledge base entry active status"""
    try:
        # Toggle active status in database
        # This would be implemented in the database service
        
        return jsonify({
            'success': True,
            'message': 'Knowledge base entry updated'
        })
    
    except Exception as e:
        current_app.logger.error(f"Error toggling KB entry: {e}")
        return jsonify({'success': False, 'message': 'Update failed'}), 500

# Error handlers specific to admin routes
@admin_bp.errorhandler(403)
def admin_forbidden(error):
    """Handle admin access denied"""
    if request.is_json:
        return jsonify({'error': 'Access denied', 'message': 'Admin privileges required'}), 403
    else:
        return render_template('admin/error.html', 
                             error="Access denied. Admin privileges required.",
                             error_code=403), 403

@admin_bp.route('/knowledge-management')
@admin_required
def knowledge_management():
    """Knowledge management dashboard"""
    try:
        bank_knowledge = BankKnowledgeService()
        
        # Get knowledge statistics
        knowledge_stats = {
            'total_categories': len(bank_knowledge.knowledge_base),
            'bank_info': bool(bank_knowledge.knowledge_base.get('bank_info')),
            'products': len(bank_knowledge.knowledge_base.get('products_services', {}).get('accounts', {})),
            'branches': len(bank_knowledge.knowledge_base.get('branches_atms', {}).get('branches', {})),
            'policies': len(bank_knowledge.knowledge_base.get('policies', {})),
            'faqs': len(bank_knowledge.knowledge_base.get('faqs', {}))
        }
        
        return render_template('admin/knowledge_management.html', 
                             stats=knowledge_stats,
                             categories=list(bank_knowledge.knowledge_base.keys()))
    except Exception as e:
        flash(f'Error loading knowledge management: {e}', 'error')
        return redirect(url_for('admin.dashboard'))

@admin_bp.route('/api/knowledge/search')
@admin_required
def search_knowledge():
    """Search bank knowledge base"""
    try:
        query = request.args.get('q', '')
        if not query:
            return jsonify({'error': 'Query parameter required'}), 400
        
        bank_knowledge = BankKnowledgeService()
        results = bank_knowledge.search_knowledge(query)
        
        return jsonify({
            'success': True,
            'results': results[:10],  # Limit to top 10 results
            'total': len(results)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@admin_bp.errorhandler(404)
def admin_not_found(error):
    """Handle admin 404 errors"""
    if request.is_json:
        return jsonify({'error': 'Not found', 'message': 'Admin resource not found'}), 404
    else:
        return render_template('admin/error.html', 
                             error="Admin resource not found.",
                             error_code=404), 404

# Website Management Routes
@admin_bp.route('/website-management')
@admin_required
def website_management():
    """Website scraping management dashboard"""
    try:
        website_config = WebsiteConfigService()
        config_summary = website_config.get_config_summary()
        
        # Get chatbot service to check web scraping status
        chatbot_service = current_app.chatbot_service
        web_status = chatbot_service.get_web_content_status()
        
        return render_template('admin/website_management.html', 
                             config=config_summary,
                             web_status=web_status)
    except Exception as e:
        flash(f'Error loading website management: {e}', 'error')
        return redirect(url_for('admin.dashboard'))

@admin_bp.route('/api/website/add-url', methods=['POST'])
@admin_required
def add_website_url():
    """Add a new website URL for scraping"""
    try:
        data = request.get_json()
        url = data.get('url', '').strip()
        description = data.get('description', '').strip()
        
        if not url:
            return jsonify({'success': False, 'error': 'URL is required'}), 400
        
        website_config = WebsiteConfigService()
        success = website_config.add_url(url, description)
        
        if success:
            # Update chatbot service with new URLs
            chatbot_service = current_app.chatbot_service
            enabled_urls = website_config.get_enabled_urls()
            chatbot_service.configure_website_urls(enabled_urls)
            
            return jsonify({'success': True, 'message': 'URL added successfully'})
        else:
            return jsonify({'success': False, 'error': 'URL already exists or invalid'}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@admin_bp.route('/api/website/remove-url', methods=['POST'])
@admin_required
def remove_website_url():
    """Remove a website URL"""
    try:
        data = request.get_json()
        url = data.get('url', '').strip()
        
        if not url:
            return jsonify({'success': False, 'error': 'URL is required'}), 400
        
        website_config = WebsiteConfigService()
        success = website_config.remove_url(url)
        
        if success:
            # Update chatbot service
            chatbot_service = current_app.chatbot_service
            enabled_urls = website_config.get_enabled_urls()
            chatbot_service.configure_website_urls(enabled_urls)
            
            return jsonify({'success': True, 'message': 'URL removed successfully'})
        else:
            return jsonify({'success': False, 'error': 'URL not found'}), 404
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@admin_bp.route('/api/website/toggle-url', methods=['POST'])
@admin_required
def toggle_website_url():
    """Toggle URL enabled/disabled status"""
    try:
        data = request.get_json()
        url = data.get('url', '').strip()
        
        if not url:
            return jsonify({'success': False, 'error': 'URL is required'}), 400
        
        website_config = WebsiteConfigService()
        success = website_config.toggle_url(url)
        
        if success:
            # Update chatbot service
            chatbot_service = current_app.chatbot_service
            enabled_urls = website_config.get_enabled_urls()
            chatbot_service.configure_website_urls(enabled_urls)
            
            return jsonify({'success': True, 'message': 'URL status updated'})
        else:
            return jsonify({'success': False, 'error': 'URL not found'}), 404
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@admin_bp.route('/api/website/scrape-now', methods=['POST'])
@admin_required
def scrape_website_now():
    """Trigger immediate website scraping"""
    try:
        data = request.get_json() or {}
        max_pages = data.get('max_pages', 20)
        
        website_config = WebsiteConfigService()
        
        if not website_config.is_scraping_enabled():
            return jsonify({'success': False, 'error': 'Web scraping is disabled'}), 400
        
        # Get enabled URLs and configure chatbot
        enabled_urls = website_config.get_enabled_urls()
        
        if not enabled_urls:
            return jsonify({'success': False, 'error': 'No URLs configured for scraping'}), 400
        
        chatbot_service = current_app.chatbot_service
        chatbot_service.configure_website_urls(enabled_urls)
        
        # Start scraping
        scrape_result = chatbot_service.scrape_website_content(max_pages)
        
        if scrape_result.get('error'):
            return jsonify({'success': False, 'error': scrape_result['error']}), 500
        
        # Update URL statuses
        for page in scrape_result.get('pages', []):
            url = page.get('url')
            success = not page.get('error')
            scraped_at = page.get('scraped_at')
            website_config.update_url_status(url, success, scraped_at)
        
        return jsonify({
            'success': True,
            'message': 'Website scraping completed',
            'summary': scrape_result.get('summary', {})
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@admin_bp.route('/api/website/settings', methods=['GET', 'POST'])
@admin_required
def website_settings():
    """Get or update website scraping settings"""
    website_config = WebsiteConfigService()
    
    if request.method == 'GET':
        return jsonify({
            'success': True,
            'settings': website_config.get_scraping_settings()
        })
    
    try:
        data = request.get_json()
        success = website_config.update_scraping_settings(data)
        
        if success:
            return jsonify({'success': True, 'message': 'Settings updated successfully'})
        else:
            return jsonify({'success': False, 'error': 'Failed to update settings'}), 500
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500
