/**
 * Voice Integration JavaScript for Amantin Kasei Banking Chatbot
 * Handles browser-based speech recognition and audio playback
 */

class VoiceManager {
    constructor() {
        this.isListening = false;
        this.isPlaying = false;
        this.recognition = null;
        this.synthesis = window.speechSynthesis;
        this.voices = [];
        
        // Voice settings
        this.voiceSettings = {
            language: 'en-US',
            rate: 1.0,
            pitch: 1.0,
            volume: 0.8,
            voiceIndex: 0
        };
        
        // Initialize speech recognition
        this.initSpeechRecognition();
        
        // Load available voices
        this.loadVoices();
        
        // UI elements
        this.initUI();
    }
    
    initSpeechRecognition() {
        // Check for browser support
        if ('webkitSpeechRecognition' in window) {
            this.recognition = new webkitSpeechRecognition();
        } else if ('SpeechRecognition' in window) {
            this.recognition = new SpeechRecognition();
        } else {
            console.warn('Speech recognition not supported in this browser');
            return;
        }
        
        // Configure speech recognition
        this.recognition.continuous = false;
        this.recognition.interimResults = false;
        this.recognition.lang = this.voiceSettings.language;
        this.recognition.maxAlternatives = 1;
        
        // Event handlers
        this.recognition.onstart = () => {
            console.log('Voice recognition started');
            this.isListening = true;
            this.updateUI();
            this.showListeningIndicator();
        };
        
        this.recognition.onresult = (event) => {
            const transcript = event.results[0][0].transcript;
            const confidence = event.results[0][0].confidence;
            
            console.log('Voice input:', transcript, 'Confidence:', confidence);
            
            this.handleVoiceInput(transcript, confidence);
        };
        
        this.recognition.onerror = (event) => {
            console.error('Voice recognition error:', event.error);
            this.handleVoiceError(event.error);
            this.isListening = false;
            this.updateUI();
        };
        
        this.recognition.onend = () => {
            console.log('Voice recognition ended');
            this.isListening = false;
            this.updateUI();
            this.hideListeningIndicator();
        };
    }
    
    loadVoices() {
        this.voices = this.synthesis.getVoices();
        
        if (this.voices.length === 0) {
            // Voices might not be loaded yet
            this.synthesis.onvoiceschanged = () => {
                this.voices = this.synthesis.getVoices();
                this.selectBestVoice();
            };
        } else {
            this.selectBestVoice();
        }
    }
    
    selectBestVoice() {
        // Try to find a good voice for banking (professional, clear)
        const preferredVoices = [
            'Google UK English Female',
            'Google US English Female',
            'Microsoft Zira - English (United States)',
            'Microsoft Hazel - English (Great Britain)',
            'Alex',
            'Samantha'
        ];
        
        for (const preferred of preferredVoices) {
            const voice = this.voices.find(v => v.name.includes(preferred));
            if (voice) {
                this.voiceSettings.voiceIndex = this.voices.indexOf(voice);
                break;
            }
        }
        
        // Fallback to first English voice
        if (this.voiceSettings.voiceIndex === 0) {
            const englishVoice = this.voices.find(v => v.lang.startsWith('en'));
            if (englishVoice) {
                this.voiceSettings.voiceIndex = this.voices.indexOf(englishVoice);
            }
        }
    }
    
    initUI() {
        // Create voice control buttons if they don't exist
        if (!document.getElementById('voice-controls')) {
            this.createVoiceControls();
        }
        
        // Attach event listeners
        this.attachEventListeners();
    }
    
    createVoiceControls() {
        const chatContainer = document.querySelector('.chat-container') || document.body;
        
        const voiceControls = document.createElement('div');
        voiceControls.id = 'voice-controls';
        voiceControls.className = 'voice-controls';
        voiceControls.innerHTML = `
            <div class="voice-buttons">
                <button id="voice-listen-btn" class="voice-btn listen-btn" title="Start Voice Input">
                    <i class="fas fa-microphone"></i>
                    <span>Speak</span>
                </button>
                <button id="voice-stop-btn" class="voice-btn stop-btn" title="Stop Listening" style="display: none;">
                    <i class="fas fa-stop"></i>
                    <span>Stop</span>
                </button>
                <button id="voice-settings-btn" class="voice-btn settings-btn" title="Voice Settings">
                    <i class="fas fa-cog"></i>
                </button>
            </div>
            <div id="voice-indicator" class="voice-indicator" style="display: none;">
                <div class="listening-animation">
                    <span></span><span></span><span></span>
                </div>
                <span class="listening-text">Listening...</span>
            </div>
            <div id="voice-settings-panel" class="voice-settings-panel" style="display: none;">
                <h3>Voice Settings</h3>
                <div class="setting-group">
                    <label>Voice:</label>
                    <select id="voice-select"></select>
                </div>
                <div class="setting-group">
                    <label>Speed:</label>
                    <input type="range" id="voice-rate" min="0.5" max="2" step="0.1" value="1">
                    <span id="voice-rate-value">1.0</span>
                </div>
                <div class="setting-group">
                    <label>Volume:</label>
                    <input type="range" id="voice-volume" min="0" max="1" step="0.1" value="0.8">
                    <span id="voice-volume-value">0.8</span>
                </div>
                <div class="setting-group">
                    <label>Auto-speak responses:</label>
                    <input type="checkbox" id="voice-auto-speak" checked>
                </div>
            </div>
        `;
        
        chatContainer.appendChild(voiceControls);
        
        // Add CSS styles
        this.addVoiceStyles();
        
        // Populate voice select
        this.populateVoiceSelect();
    }
    
    addVoiceStyles() {
        if (document.getElementById('voice-styles')) return;
        
        const styles = document.createElement('style');
        styles.id = 'voice-styles';
        styles.textContent = `
            .voice-controls {
                position: fixed;
                bottom: 20px;
                right: 20px;
                z-index: 1000;
                background: rgba(255, 255, 255, 0.95);
                border-radius: 15px;
                padding: 15px;
                box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
                backdrop-filter: blur(10px);
                border: 1px solid rgba(0, 51, 102, 0.2);
            }
            
            .voice-buttons {
                display: flex;
                gap: 10px;
                align-items: center;
            }
            
            .voice-btn {
                display: flex;
                align-items: center;
                gap: 8px;
                padding: 12px 16px;
                border: none;
                border-radius: 25px;
                cursor: pointer;
                font-size: 14px;
                font-weight: 500;
                transition: all 0.3s ease;
                background: linear-gradient(135deg, #003366, #0066cc);
                color: white;
            }
            
            .voice-btn:hover {
                transform: translateY(-2px);
                box-shadow: 0 4px 12px rgba(0, 51, 102, 0.3);
            }
            
            .voice-btn.active {
                background: linear-gradient(135deg, #cc3300, #ff6600);
                animation: pulse 2s infinite;
            }
            
            .voice-btn i {
                font-size: 16px;
            }
            
            .voice-indicator {
                display: flex;
                align-items: center;
                gap: 10px;
                margin-top: 10px;
                padding: 10px;
                background: rgba(0, 51, 102, 0.1);
                border-radius: 10px;
            }
            
            .listening-animation {
                display: flex;
                gap: 3px;
            }
            
            .listening-animation span {
                width: 4px;
                height: 20px;
                background: #0066cc;
                border-radius: 2px;
                animation: listening-wave 1.5s ease-in-out infinite;
            }
            
            .listening-animation span:nth-child(2) {
                animation-delay: 0.1s;
            }
            
            .listening-animation span:nth-child(3) {
                animation-delay: 0.2s;
            }
            
            .listening-text {
                color: #003366;
                font-weight: 500;
            }
            
            .voice-settings-panel {
                position: absolute;
                bottom: 100%;
                right: 0;
                width: 300px;
                background: white;
                border-radius: 10px;
                padding: 20px;
                box-shadow: 0 8px 30px rgba(0, 0, 0, 0.15);
                border: 1px solid rgba(0, 51, 102, 0.2);
                margin-bottom: 10px;
            }
            
            .voice-settings-panel h3 {
                margin: 0 0 15px 0;
                color: #003366;
                font-size: 18px;
            }
            
            .setting-group {
                margin-bottom: 15px;
            }
            
            .setting-group label {
                display: block;
                margin-bottom: 5px;
                color: #333;
                font-weight: 500;
            }
            
            .setting-group select,
            .setting-group input[type="range"] {
                width: 100%;
                padding: 5px;
                border: 1px solid #ddd;
                border-radius: 5px;
            }
            
            @keyframes pulse {
                0%, 100% { transform: scale(1); }
                50% { transform: scale(1.05); }
            }
            
            @keyframes listening-wave {
                0%, 100% { height: 10px; }
                50% { height: 25px; }
            }
            
            @media (max-width: 768px) {
                .voice-controls {
                    bottom: 10px;
                    right: 10px;
                    left: 10px;
                }
                
                .voice-settings-panel {
                    width: 100%;
                    right: 0;
                }
            }
        `;
        
        document.head.appendChild(styles);
    }
    
    populateVoiceSelect() {
        const voiceSelect = document.getElementById('voice-select');
        if (!voiceSelect) return;
        
        voiceSelect.innerHTML = '';
        this.voices.forEach((voice, index) => {
            const option = document.createElement('option');
            option.value = index;
            option.textContent = `${voice.name} (${voice.lang})`;
            if (index === this.voiceSettings.voiceIndex) {
                option.selected = true;
            }
            voiceSelect.appendChild(option);
        });
    }
    
    attachEventListeners() {
        // Listen button
        const listenBtn = document.getElementById('voice-listen-btn');
        if (listenBtn) {
            listenBtn.addEventListener('click', () => this.startListening());
        }
        
        // Stop button
        const stopBtn = document.getElementById('voice-stop-btn');
        if (stopBtn) {
            stopBtn.addEventListener('click', () => this.stopListening());
        }
        
        // Settings button
        const settingsBtn = document.getElementById('voice-settings-btn');
        if (settingsBtn) {
            settingsBtn.addEventListener('click', () => this.toggleSettings());
        }
        
        // Settings panel controls
        this.attachSettingsListeners();
    }
    
    attachSettingsListeners() {
        // Voice selection
        const voiceSelect = document.getElementById('voice-select');
        if (voiceSelect) {
            voiceSelect.addEventListener('change', (e) => {
                this.voiceSettings.voiceIndex = parseInt(e.target.value);
            });
        }
        
        // Rate slider
        const rateSlider = document.getElementById('voice-rate');
        const rateValue = document.getElementById('voice-rate-value');
        if (rateSlider && rateValue) {
            rateSlider.addEventListener('input', (e) => {
                this.voiceSettings.rate = parseFloat(e.target.value);
                rateValue.textContent = e.target.value;
            });
        }
        
        // Volume slider
        const volumeSlider = document.getElementById('voice-volume');
        const volumeValue = document.getElementById('voice-volume-value');
        if (volumeSlider && volumeValue) {
            volumeSlider.addEventListener('input', (e) => {
                this.voiceSettings.volume = parseFloat(e.target.value);
                volumeValue.textContent = e.target.value;
            });
        }
    }
    
    startListening() {
        if (!this.recognition) {
            alert('Speech recognition is not supported in this browser');
            return;
        }
        
        if (this.isListening) return;
        
        try {
            this.recognition.start();
        } catch (error) {
            console.error('Error starting voice recognition:', error);
            alert('Error starting voice recognition. Please try again.');
        }
    }
    
    stopListening() {
        if (this.recognition && this.isListening) {
            this.recognition.stop();
        }
    }
    
    handleVoiceInput(transcript, confidence) {
        console.log('Processing voice input:', transcript);
        
        // Display user's voice input in chat
        this.displayVoiceMessage(transcript, 'user');
        
        // Send to chatbot for processing
        this.sendVoiceMessage(transcript);
    }
    
    handleVoiceError(error) {
        let message = 'Voice recognition error: ';
        switch (error) {
            case 'no-speech':
                message += 'No speech was detected. Please try again.';
                break;
            case 'audio-capture':
                message += 'Audio capture failed. Please check your microphone.';
                break;
            case 'not-allowed':
                message += 'Microphone access denied. Please allow microphone access.';
                break;
            case 'network':
                message += 'Network error. Please check your internet connection.';
                break;
            default:
                message += error;
        }
        
        console.error(message);
        this.displayVoiceMessage(message, 'error');
    }
    
    displayVoiceMessage(message, type = 'user') {
        // Integration with existing chat interface
        const chatMessages = document.querySelector('.chat-messages') || document.body;
        
        const messageElement = document.createElement('div');
        messageElement.className = `message ${type}-message voice-message`;
        
        if (type === 'user') {
            messageElement.innerHTML = `
                <div class="message-content">
                    <i class="fas fa-microphone voice-icon"></i>
                    <span>${message}</span>
                </div>
            `;
        } else if (type === 'error') {
            messageElement.innerHTML = `
                <div class="message-content error">
                    <i class="fas fa-exclamation-triangle"></i>
                    <span>${message}</span>
                </div>
            `;
        }
        
        chatMessages.appendChild(messageElement);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
    
    async sendVoiceMessage(message) {
        try {
            // Send to your existing chat API
            const response = await fetch('/api/chat/message', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    message: message,
                    isVoiceInput: true
                })
            });
            
            if (!response.ok) {
                throw new Error('Network response was not ok');
            }
            
            const data = await response.json();
            
            // Display chatbot response
            this.displayChatbotResponse(data.response);
            
            // Auto-speak response if enabled
            if (document.getElementById('voice-auto-speak')?.checked) {
                this.speakText(data.response);
            }
            
        } catch (error) {
            console.error('Error sending voice message:', error);
            this.displayVoiceMessage('Error processing your request. Please try again.', 'error');
        }
    }
    
    displayChatbotResponse(response) {
        const chatMessages = document.querySelector('.chat-messages') || document.body;
        
        const messageElement = document.createElement('div');
        messageElement.className = 'message bot-message voice-response';
        messageElement.innerHTML = `
            <div class="message-content">
                <div class="bot-avatar">
                    <i class="fas fa-robot"></i>
                </div>
                <div class="response-text">${response}</div>
                <div class="voice-actions">
                    <button class="speak-btn" onclick="voiceManager.speakText('${response.replace(/'/g, "\\'")}')">
                        <i class="fas fa-volume-up"></i>
                        Speak
                    </button>
                </div>
            </div>
        `;
        
        chatMessages.appendChild(messageElement);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
    
    speakText(text) {
        if (this.isPlaying) {
            this.synthesis.cancel();
        }
        
        // Clean text for better speech
        const cleanText = this.cleanTextForSpeech(text);
        
        const utterance = new SpeechSynthesisUtterance(cleanText);
        
        // Apply voice settings
        if (this.voices[this.voiceSettings.voiceIndex]) {
            utterance.voice = this.voices[this.voiceSettings.voiceIndex];
        }
        utterance.rate = this.voiceSettings.rate;
        utterance.pitch = this.voiceSettings.pitch;
        utterance.volume = this.voiceSettings.volume;
        
        // Event handlers
        utterance.onstart = () => {
            this.isPlaying = true;
            console.log('Started speaking');
        };
        
        utterance.onend = () => {
            this.isPlaying = false;
            console.log('Finished speaking');
        };
        
        utterance.onerror = (event) => {
            this.isPlaying = false;
            console.error('Speech synthesis error:', event);
        };
        
        this.synthesis.speak(utterance);
    }
    
    cleanTextForSpeech(text) {
        // Remove HTML tags
        text = text.replace(/<[^>]*>/g, '');
        
        // Banking-specific replacements
        const replacements = {
            'ATM': 'A T M',
            'PIN': 'P I N',
            'API': 'A P I',
            'SMS': 'S M S',
            'USD': 'U S Dollars',
            'EUR': 'Euros',
            'GBP': 'British Pounds'
        };
        
        for (const [abbrev, replacement] of Object.entries(replacements)) {
            text = text.replace(new RegExp(`\\b${abbrev}\\b`, 'gi'), replacement);
        }
        
        return text;
    }
    
    showListeningIndicator() {
        const indicator = document.getElementById('voice-indicator');
        const listenBtn = document.getElementById('voice-listen-btn');
        const stopBtn = document.getElementById('voice-stop-btn');
        
        if (indicator) indicator.style.display = 'flex';
        if (listenBtn) {
            listenBtn.style.display = 'none';
            listenBtn.classList.add('active');
        }
        if (stopBtn) stopBtn.style.display = 'flex';
    }
    
    hideListeningIndicator() {
        const indicator = document.getElementById('voice-indicator');
        const listenBtn = document.getElementById('voice-listen-btn');
        const stopBtn = document.getElementById('voice-stop-btn');
        
        if (indicator) indicator.style.display = 'none';
        if (listenBtn) {
            listenBtn.style.display = 'flex';
            listenBtn.classList.remove('active');
        }
        if (stopBtn) stopBtn.style.display = 'none';
    }
    
    toggleSettings() {
        const panel = document.getElementById('voice-settings-panel');
        if (panel) {
            panel.style.display = panel.style.display === 'none' ? 'block' : 'none';
        }
    }
    
    updateUI() {
        // Update button states based on current status
        const listenBtn = document.getElementById('voice-listen-btn');
        if (listenBtn) {
            listenBtn.disabled = this.isListening;
            if (this.isListening) {
                listenBtn.classList.add('active');
            } else {
                listenBtn.classList.remove('active');
            }
        }
    }
}

// Initialize voice manager when page loads
let voiceManager;

document.addEventListener('DOMContentLoaded', function() {
    voiceManager = new VoiceManager();
    console.log('Voice Manager initialized');
});

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = VoiceManager;
}
