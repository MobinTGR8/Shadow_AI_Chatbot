# Configuration settings for the Shadow AI Chatbot

class Config:
    # Application Settings
    APP_NAME = "Shadow AI Workplace Chatbot"
    VERSION = "2.0.0"
    DEBUG = True
    
    # Security Settings
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
    ALLOWED_AUDIO_FORMATS = ['wav', 'mp3', 'm4a', 'ogg', 'flac']
    ALLOWED_DOCUMENT_FORMATS = ['txt', 'pdf', 'docx']
    
    # AI Model Settings
    SIMILARITY_THRESHOLD = 0.3
    MAX_CONVERSATION_HISTORY = 100
    SENTIMENT_ANALYSIS_ENABLED = True
    
    # Database Settings
    DATABASE_PATH = "chatbot_conversations.db"
    BACKUP_ENABLED = True
    
    # Analytics Settings
    ANALYTICS_RETENTION_DAYS = 90
    ENABLE_USAGE_ANALYTICS = True
    
    # Risk Assessment Settings
    RISK_UPDATE_FREQUENCY = 30  # days
    COMPLIANCE_CHECK_INTERVAL = 7  # days
    
    # UI/UX Settings
    THEME = "light"
    ACCENT_COLOR = "#1f77b4"
    ENABLE_ANIMATIONS = True
    
    @classmethod
    def get_all_settings(cls):
        """Get all configuration settings"""
        return {key: value for key, value in cls.__dict__.items() 
                if not key.startswith('_') and not callable(value)}