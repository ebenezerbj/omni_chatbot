/**
 * AI Customer Service Chatbot - Modern Chat Interface JavaScript
 * Addresses communication gaps through intelligent UI interactions
 */

class ChatApp {
    constructor(config) {
        this.config = {
            sessionId: config.sessionId || '',
            userType: config.userType || 'guest',
            apiBaseUrl: config.apiBaseUrl || '/api',
            maxRetries: 3,
            retryDelay: 1000,
            typingDelay: 1000,
            ...config
        };
        
        this.currentConversationId = null;
        this.isTyping = false;
        this.messageQueue = [];
        this.retryCount = 0;
        this.voiceRecognition = null;
        this.currentRating = 0;
        
        this.init();
    }
    
    init() {
        this.setupEventListeners();
        this.setupVoiceRecognition();
        this.startNewConversation();
        this.updateCharacterCounter();
    }
    
    setupEventListeners() {
        // Chat form submission
        const chatForm = document.getElementById('chat-form');
        if (chatForm) {
            chatForm.addEventListener('submit', (e) => {
                e.preventDefault();
                this.sendMessage();
            });
        }
        
        // Message input events
        const messageInput = document.getElementById('message-input');
        if (messageInput) {
            messageInput.addEventListener('input', () => {
                this.updateCharacterCounter();
                this.handleTyping();
            });
            
            messageInput.addEventListener('keypress', (e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                    e.preventDefault();
                    this.sendMessage();
                }
            });
        }
        
        // Rating stars
        this.setupRatingStars();
        
        // Window events
        window.addEventListener('beforeunload', () => {
            this.cleanup();
        });
        
        // Visibility change (for handling tab switching)
        document.addEventListener('visibilitychange', () => {
            if (document.visibilityState === 'visible') {
                this.refreshConnection();
            }
        });
    }
    
    setupRatingStars() {
        const stars = document.querySelectorAll('.rating-stars i');
        stars.forEach((star, index) => {
            star.addEventListener('click', () => {
                this.currentRating = index + 1;
                this.updateStars();
            });
            
            star.addEventListener('mouseenter', () => {
                this.highlightStars(index + 1);
            });
        });
        
        const ratingContainer = document.querySelector('.rating-stars');
        if (ratingContainer) {
            ratingContainer.addEventListener('mouseleave', () => {
                this.updateStars();
            });
        }
    }
    
    updateStars() {
        const stars = document.querySelectorAll('.rating-stars i');
        stars.forEach((star, index) => {
            star.classList.toggle('active', index < this.currentRating);
        });
    }
    
    highlightStars(rating) {
        const stars = document.querySelectorAll('.rating-stars i');
        stars.forEach((star, index) => {
            star.classList.toggle('active', index < rating);
        });
    }
    
    setupVoiceRecognition() {
        if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
            const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
            this.voiceRecognition = new SpeechRecognition();
            
            this.voiceRecognition.continuous = false;
            this.voiceRecognition.interimResults = false;
            this.voiceRecognition.lang = 'en-US';
            
            this.voiceRecognition.onresult = (event) => {
                const transcript = event.results[0][0].transcript;
                const messageInput = document.getElementById('message-input');
                if (messageInput) {
                    messageInput.value = transcript;
                    this.updateCharacterCounter();
                }
            };
            
            this.voiceRecognition.onerror = (event) => {
                console.warn('Voice recognition error:', event.error);
                this.stopVoiceInput();
            };
            
            this.voiceRecognition.onend = () => {
                this.stopVoiceInput();
            };
        }
    }
    
    async startNewConversation() {
        try {
            const response = await this.makeApiCall('/start_conversation', 'POST', {});
            
            if (response.success) {
                this.currentConversationId = response.conversation_id;
            }
        } catch (error) {
            console.error('Failed to start conversation:', error);
            this.showError('Failed to initialize chat. Please refresh the page.');
        }
    }
    
    async sendMessage() {
        const messageInput = document.getElementById('message-input');
        const message = messageInput.value.trim();
        
        if (!message || this.isTyping) {
            return;
        }
        
        // Clear input and show user message
        messageInput.value = '';
        this.updateCharacterCounter();
        this.addMessage('user', message);
        
        // Show typing indicator
        this.showTypingIndicator();
        
        try {
            const response = await this.makeApiCall('/chat', 'POST', {
                message: message,
                conversation_id: this.currentConversationId
            });
            
            this.hideTypingIndicator();
            
            if (response.success) {
                this.currentConversationId = response.conversation_id;
                
                // Add bot response
                this.addMessage('bot', response.message, {
                    intent: response.intent,
                    sentiment: response.sentiment,
                    confidence: response.confidence,
                    source: response.source
                });
                
                // Handle escalation
                if (response.escalated) {
                    this.handleEscalation(response);
                }
                
                // Show quick replies
                if (response.quick_replies && response.quick_replies.length > 0) {
                    this.showQuickReplies(response.quick_replies);
                }
                
                // Show suggestions
                if (response.suggestions && response.suggestions.length > 0) {
                    this.showSuggestions(response.suggestions);
                }
                
                this.retryCount = 0; // Reset retry count on success
                
            } else {
                this.showError(response.message || 'Failed to send message');
            }
            
        } catch (error) {
            this.hideTypingIndicator();
            console.error('Error sending message:', error);
            
            if (this.retryCount < this.config.maxRetries) {
                this.retryCount++;
                setTimeout(() => {
                    this.sendMessage();
                }, this.config.retryDelay * this.retryCount);
            } else {
                this.showError('Failed to send message. Please try again.');
                this.retryCount = 0;
            }
        }
    }
    
    async sendQuickReply(text) {
        // Hide quick replies
        this.hideQuickReplies();
        
        // Add user message
        this.addMessage('user', text);
        
        // Show typing indicator
        this.showTypingIndicator();
        
        try {
            const response = await this.makeApiCall('/quick_reply', 'POST', {
                text: text,
                conversation_id: this.currentConversationId
            });
            
            this.hideTypingIndicator();
            
            if (response.success) {
                this.addMessage('bot', response.message, {
                    intent: response.intent,
                    sentiment: response.sentiment,
                    confidence: response.confidence,
                    source: response.source
                });
                
                // Handle any follow-up quick replies
                if (response.quick_replies && response.quick_replies.length > 0) {
                    this.showQuickReplies(response.quick_replies);
                }
            }
            
        } catch (error) {
            this.hideTypingIndicator();
            console.error('Error sending quick reply:', error);
            this.showError('Failed to process your selection. Please try again.');
        }
    }
    
    addMessage(type, content, metadata = {}) {
        const messagesContainer = document.getElementById('chat-messages');
        
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${type}-message fade-in`;
        
        const avatarDiv = document.createElement('div');
        avatarDiv.className = 'message-avatar';
        avatarDiv.innerHTML = type === 'bot' ? '<i class="fas fa-robot"></i>' : '<i class="fas fa-user"></i>';
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        
        const bubbleDiv = document.createElement('div');
        bubbleDiv.className = 'message-bubble';
        
        // Apply special styling based on metadata
        if (metadata.source === 'escalation_handler') {
            bubbleDiv.classList.add('warning');
        } else if (metadata.confidence && metadata.confidence < 0.5) {
            bubbleDiv.classList.add('info');
        }
        
        // Format message content
        const formattedContent = this.formatMessageContent(content);
        bubbleDiv.innerHTML = formattedContent;
        
        const timeDiv = document.createElement('div');
        timeDiv.className = 'message-time';
        timeDiv.innerHTML = `<small class="text-muted">${this.formatTime(new Date())}</small>`;
        
        contentDiv.appendChild(bubbleDiv);
        contentDiv.appendChild(timeDiv);
        messageDiv.appendChild(avatarDiv);
        messageDiv.appendChild(contentDiv);
        
        // Add metadata attributes for analytics
        if (metadata.intent) {
            messageDiv.dataset.intent = metadata.intent;
        }
        if (metadata.sentiment) {
            messageDiv.dataset.sentiment = metadata.sentiment;
        }
        if (metadata.confidence) {
            messageDiv.dataset.confidence = metadata.confidence;
        }
        
        messagesContainer.appendChild(messageDiv);
        this.scrollToBottom();
        
        // Add sound notification for bot messages
        if (type === 'bot' && 'Audio' in window) {
            try {
                // Create subtle notification sound
                const audioContext = new (window.AudioContext || window.webkitAudioContext)();
                const oscillator = audioContext.createOscillator();
                const gainNode = audioContext.createGain();
                
                oscillator.connect(gainNode);
                gainNode.connect(audioContext.destination);
                
                oscillator.frequency.setValueAtTime(800, audioContext.currentTime);
                gainNode.gain.setValueAtTime(0.1, audioContext.currentTime);
                gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.3);
                
                oscillator.start();
                oscillator.stop(audioContext.currentTime + 0.3);
            } catch (e) {
                // Ignore audio errors
            }
        }
    }
    
    formatMessageContent(content) {
        // Convert URLs to links
        const urlRegex = /(https?:\/\/[^\s]+)/g;
        content = content.replace(urlRegex, '<a href="$1" target="_blank" rel="noopener noreferrer">$1</a>');
        
        // Convert line breaks to <br>
        content = content.replace(/\n/g, '<br>');
        
        // Convert **bold** to <strong>
        content = content.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
        
        // Convert *italic* to <em>
        content = content.replace(/\*(.*?)\*/g, '<em>$1</em>');
        
        // Convert `code` to <code>
        content = content.replace(/`(.*?)`/g, '<code>$1</code>');
        
        return content;
    }
    
    formatTime(date) {
        return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    }
    
    showTypingIndicator() {
        this.isTyping = true;
        const typingIndicator = document.getElementById('typing-indicator');
        if (typingIndicator) {
            typingIndicator.style.display = 'block';
            this.scrollToBottom();
        }
    }
    
    hideTypingIndicator() {
        this.isTyping = false;
        const typingIndicator = document.getElementById('typing-indicator');
        if (typingIndicator) {
            typingIndicator.style.display = 'none';
        }
    }
    
    showQuickReplies(replies) {
        const container = document.getElementById('quick-replies-container');
        const repliesDiv = document.getElementById('quick-replies');
        
        if (!container || !repliesDiv) return;
        
        repliesDiv.innerHTML = '';
        
        replies.forEach(reply => {
            const button = document.createElement('button');
            button.className = 'quick-reply-btn';
            button.textContent = reply;
            button.addEventListener('click', () => this.sendQuickReply(reply));
            repliesDiv.appendChild(button);
        });
        
        container.style.display = 'block';
        this.scrollToBottom();
    }
    
    hideQuickReplies() {
        const container = document.getElementById('quick-replies-container');
        if (container) {
            container.style.display = 'none';
        }
    }
    
    showSuggestions(suggestions) {
        // This could display suggestions in a tooltip or sidebar
        console.log('Suggestions:', suggestions);
    }
    
    handleEscalation(response) {
        const escalationDiv = document.createElement('div');
        escalationDiv.className = 'escalation-notice bounce-in';
        escalationDiv.innerHTML = `
            <i class="fas fa-user-plus"></i>
            <strong>Escalated to Human Agent</strong><br>
            ${response.ticket_number ? `Ticket #${response.ticket_number}` : ''}
        `;
        
        const messagesContainer = document.getElementById('chat-messages');
        messagesContainer.appendChild(escalationDiv);
        this.scrollToBottom();
    }
    
    showError(message) {
        this.addMessage('bot', `⚠️ ${message}`, { source: 'error' });
    }
    
    scrollToBottom() {
        const messagesContainer = document.getElementById('chat-messages');
        if (messagesContainer) {
            messagesContainer.scrollTop = messagesContainer.scrollHeight;
        }
    }
    
    updateCharacterCounter() {
        const messageInput = document.getElementById('message-input');
        const charCount = document.getElementById('char-count');
        
        if (messageInput && charCount) {
            const length = messageInput.value.length;
            charCount.textContent = length;
            
            // Change color based on character count
            if (length > 800) {
                charCount.style.color = '#dc3545';
            } else if (length > 600) {
                charCount.style.color = '#ffc107';
            } else {
                charCount.style.color = '#6c757d';
            }
        }
    }
    
    handleTyping() {
        // Send typing indicator to server (could be used for analytics)
        clearTimeout(this.typingTimeout);
        this.typingTimeout = setTimeout(() => {
            this.makeApiCall('/typing', 'POST', {
                conversation_id: this.currentConversationId
            }).catch(() => {}); // Ignore errors for typing indicators
        }, 1000);
    }
    
    toggleVoiceInput() {
        if (!this.voiceRecognition) {
            alert('Voice input is not supported in your browser.');
            return;
        }
        
        const voiceIcon = document.getElementById('voice-icon');
        
        if (this.voiceRecognition.recording) {
            this.stopVoiceInput();
        } else {
            this.startVoiceInput();
        }
    }
    
    startVoiceInput() {
        if (!this.voiceRecognition) return;
        
        const voiceIcon = document.getElementById('voice-icon');
        try {
            this.voiceRecognition.start();
            this.voiceRecognition.recording = true;
            
            if (voiceIcon) {
                voiceIcon.className = 'fas fa-stop';
                voiceIcon.style.color = '#dc3545';
            }
        } catch (error) {
            console.warn('Failed to start voice recognition:', error);
        }
    }
    
    stopVoiceInput() {
        if (!this.voiceRecognition) return;
        
        const voiceIcon = document.getElementById('voice-icon');
        try {
            this.voiceRecognition.stop();
            this.voiceRecognition.recording = false;
            
            if (voiceIcon) {
                voiceIcon.className = 'fas fa-microphone';
                voiceIcon.style.color = '';
            }
        } catch (error) {
            console.warn('Failed to stop voice recognition:', error);
        }
    }
    
    async escalateToHuman() {
        const modal = new bootstrap.Modal(document.getElementById('escalationModal'));
        modal.show();
    }
    
    async confirmEscalation() {
        const reasonTextarea = document.getElementById('escalation-reason');
        const reason = reasonTextarea ? reasonTextarea.value.trim() : '';
        
        try {
            const response = await this.makeApiCall('/escalate', 'POST', {
                conversation_id: this.currentConversationId,
                reason: reason
            });
            
            if (response.success) {
                this.addMessage('bot', response.message, { source: 'escalation_handler' });
                
                // Close modal
                const modal = bootstrap.Modal.getInstance(document.getElementById('escalationModal'));
                if (modal) {
                    modal.hide();
                }
                
                // Clear reason
                if (reasonTextarea) {
                    reasonTextarea.value = '';
                }
            } else {
                this.showError(response.message || 'Failed to escalate conversation');
            }
            
        } catch (error) {
            console.error('Error escalating conversation:', error);
            this.showError('Failed to escalate conversation. Please try again.');
        }
    }
    
    async submitSatisfactionSurvey() {
        const comment = document.getElementById('satisfaction-comment').value;
        const clarity = document.getElementById('communication-clarity').value;
        const helpfulness = document.getElementById('response-helpfulness').value;
        const satisfaction = document.getElementById('resolution-satisfaction').value;
        
        if (this.currentRating === 0) {
            alert('Please provide a rating before submitting.');
            return;
        }
        
        try {
            const response = await this.makeApiCall('/feedback', 'POST', {
                conversation_id: this.currentConversationId,
                rating: this.currentRating,
                comment: comment,
                communication_clarity: clarity || null,
                response_helpfulness: helpfulness || null,
                resolution_satisfaction: satisfaction || null,
                feedback_type: 'overall_experience'
            });
            
            if (response.success) {
                // Close modal
                const modal = bootstrap.Modal.getInstance(document.getElementById('satisfactionModal'));
                if (modal) {
                    modal.hide();
                }
                
                this.addMessage('bot', 'Thank you for your feedback! It helps us improve our service.', { 
                    source: 'feedback_handler' 
                });
                
                // Reset form
                this.currentRating = 0;
                this.updateStars();
                document.getElementById('satisfaction-form').reset();
            }
            
        } catch (error) {
            console.error('Error submitting feedback:', error);
            alert('Failed to submit feedback. Please try again.');
        }
    }
    
    clearChat() {
        if (confirm('Are you sure you want to clear the chat? This action cannot be undone.')) {
            const messagesContainer = document.getElementById('chat-messages');
            if (messagesContainer) {
                messagesContainer.innerHTML = '';
            }
            
            this.hideQuickReplies();
            this.startNewConversation();
        }
    }
    
    refreshConnection() {
        // Check connection status and reconnect if needed
        this.makeApiCall('/health')
            .then(() => {
                this.updateConnectionStatus(true);
            })
            .catch(() => {
                this.updateConnectionStatus(false);
            });
    }
    
    updateConnectionStatus(isConnected) {
        const statusIndicator = document.querySelector('.status-indicator');
        const statusText = document.getElementById('status-text');
        
        if (statusIndicator && statusText) {
            if (isConnected) {
                statusIndicator.className = 'status-indicator online';
                statusText.textContent = 'Online';
            } else {
                statusIndicator.className = 'status-indicator offline';
                statusText.textContent = 'Offline';
            }
        }
    }
    
    async makeApiCall(endpoint, method = 'GET', data = null) {
        const url = `${this.config.apiBaseUrl}${endpoint}`;
        const options = {
            method: method,
            headers: {
                'Content-Type': 'application/json',
            },
            credentials: 'same-origin'
        };
        
        if (data && method !== 'GET') {
            options.body = JSON.stringify(data);
        }
        
        const response = await fetch(url, options);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        return await response.json();
    }
    
    cleanup() {
        // Clean up resources before page unload
        if (this.voiceRecognition && this.voiceRecognition.recording) {
            this.stopVoiceInput();
        }
        
        clearTimeout(this.typingTimeout);
    }
}

// Global functions that can be called from HTML
window.sendQuickMessage = function(message) {
    if (window.chatApp) {
        const messageInput = document.getElementById('message-input');
        if (messageInput) {
            messageInput.value = message;
            window.chatApp.sendMessage();
        }
    }
};

window.clearChat = function() {
    if (window.chatApp) {
        window.chatApp.clearChat();
    }
};

window.escalateToHuman = function() {
    if (window.chatApp) {
        window.chatApp.escalateToHuman();
    }
};

window.confirmEscalation = function() {
    if (window.chatApp) {
        window.chatApp.confirmEscalation();
    }
};

window.submitSatisfactionSurvey = function() {
    if (window.chatApp) {
        window.chatApp.submitSatisfactionSurvey();
    }
};

window.toggleVoiceInput = function() {
    if (window.chatApp) {
        window.chatApp.toggleVoiceInput();
    }
};

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    // Check if chat app should be initialized
    if (typeof window.chatApp === 'undefined' && document.getElementById('chat-messages')) {
        console.log('Chat interface detected but ChatApp not initialized. Please check the initialization script.');
    }
});
