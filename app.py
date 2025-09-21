"""
Modern AI Customer Service Chatbot - Flask Application
Entry point for the Flask application
"""

from flask import Flask
from flask_cors import CORS
from config.config import Config
# Import the db instance
from app.models import db
# Use the proper database service
from app.services.database_service import DatabaseService
from app.services.chatbot_service import ChatbotService
from app.services.nlp_service import NLPService
from app.services.voice_service import VoiceService, create_voice_routes

def create_app():
    app = Flask(__name__, 
                template_folder='app/templates',
                static_folder='app/static')
    app.config.from_object(Config)
    
    # Ensure session works properly
    app.secret_key = app.config['SECRET_KEY']
    
    # Initialize extensions
    CORS(app, supports_credentials=True)  # Enable credentials for sessions
    
    # Initialize SQLAlchemy with the app
    db.init_app(app)
    
    # Initialize services
    app.chatbot_service = ChatbotService()
    app.nlp_service = NLPService()
    app.database_service = DatabaseService()
    # Add alias for compatibility
    app.db_service = app.database_service
    
    # Initialize Voice Service
    app.voice_service = VoiceService()
    
    # Register blueprints
    from app.routes.main_routes import main_bp
    from app.routes.api_routes import api_bp
    from app.routes.admin_routes import admin_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(admin_bp, url_prefix='/admin')
    
    # Register voice routes
    create_voice_routes(app, app.voice_service)
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
