"""
Admin routes for managing bank knowledge and information
"""

from flask import render_template, request, jsonify, flash, redirect, url_for
from app.routes.admin_routes import admin_bp
from app.services.bank_knowledge_service import BankKnowledgeService
import json

@admin_bp.route('/knowledge-management')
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

@admin_bp.route('/api/knowledge/category/<category>')
def get_knowledge_category(category):
    """Get knowledge by category"""
    try:
        bank_knowledge = BankKnowledgeService()
        content = bank_knowledge.get_knowledge_by_category(category)
        
        if not content:
            return jsonify({'error': 'Category not found'}), 404
        
        return jsonify({
            'success': True,
            'category': category,
            'content': content
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@admin_bp.route('/api/knowledge/contextual')
def get_contextual_knowledge():
    """Get contextual knowledge for specific intent"""
    try:
        intent = request.args.get('intent', '')
        entities = request.args.get('entities', '{}')
        
        try:
            entities_dict = json.loads(entities)
        except:
            entities_dict = {}
        
        bank_knowledge = BankKnowledgeService()
        context_info = bank_knowledge.get_contextual_information(intent, entities_dict)
        
        return jsonify({
            'success': True,
            'intent': intent,
            'context_info': context_info
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@admin_bp.route('/knowledge/test-chatbot')
def test_chatbot_knowledge():
    """Test chatbot with knowledge base"""
    return render_template('admin/test_chatbot_knowledge.html')

@admin_bp.route('/api/knowledge/test-query', methods=['POST'])
def test_knowledge_query():
    """Test a query against the knowledge base"""
    try:
        data = request.get_json()
        query = data.get('query', '')
        intent = data.get('intent', '')
        
        if not query:
            return jsonify({'error': 'Query required'}), 400
        
        bank_knowledge = BankKnowledgeService()
        
        # Search knowledge
        search_results = bank_knowledge.search_knowledge(query)
        
        # Get contextual information
        context_info = bank_knowledge.get_contextual_information(intent) if intent else {}
        
        return jsonify({
            'success': True,
            'query': query,
            'intent': intent,
            'search_results': search_results[:3],
            'contextual_info': context_info,
            'suggestions': [
                'Try different keywords',
                'Be more specific about your question',
                'Contact customer service for complex queries'
            ]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500
