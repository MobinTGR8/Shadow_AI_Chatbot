# Configuration settings for the Shadow AI Chatbot

class Config:
    # Application Settings
    APP_NAME = "Shadow AI Workplace Chatbot"
    VERSION = "2.1.0"  # Updated with quick wins
    DEBUG = True
    
    # Security Settings
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
    ALLOWED_AUDIO_FORMATS = ['wav', 'mp3', 'm4a', 'ogg', 'flac']
    ALLOWED_DOCUMENT_FORMATS = ['txt', 'pdf', 'docx']
    
    # AI Model Settings
    SIMILARITY_THRESHOLD = 0.3
    MAX_CONVERSATION_HISTORY = 100
    SENTIMENT_ANALYSIS_ENABLED = True
    
    # UI Settings
    SAMPLE_QUESTIONS = [
        "What is Shadow AI?",
        "What are the security risks of using unauthorized AI tools?",
        "How can AI improve workplace productivity?",
        "What governance frameworks exist for AI management?",
        "Tell me about compliance risks with Shadow AI",
        "How to create an AI usage policy?",
        "What are the benefits of Shadow AI?",
        "How to calculate AI risk for my organization?"
    ]
    
    # Risk Calculator Defaults
    DEFAULT_EMPLOYEES = 100
    DEFAULT_SALARY = 60000
    DEFAULT_PRODUCTIVITY_GAIN = 15
    DEFAULT_INCIDENTS = 2
    DEFAULT_INCIDENT_COST = 50000
    DEFAULT_IMPLEMENTATION_COST = 25000
    
    @classmethod
    def get_all_settings(cls):
        """Get all configuration settings"""
        return {key: value for key, value in cls.__dict__.items() 
                if not key.startswith('_') and not callable(value)}