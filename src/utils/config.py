class Config:
    # Application Settings
    APP_NAME = "Shadow AI Workplace Chatbot"
    VERSION = "2.2.0"  # Updated with comprehensive improvements
    DEBUG = False
    
    # Security Settings
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
    ALLOWED_AUDIO_FORMATS = ['wav', 'mp3', 'm4a', 'ogg', 'flac']
    ALLOWED_DOCUMENT_FORMATS = ['txt', 'pdf', 'docx']
    ALLOWED_DOMAINS = ['company.com', 'organization.org']
    
    # AI Model Settings
    SIMILARITY_THRESHOLD = 0.3
    MAX_CONVERSATION_HISTORY = 100
    SENTIMENT_ANALYSIS_ENABLED = True
    
    # Detection Thresholds
    DETECTION_THRESHOLD = 0.75
    NETWORK_ANALYSIS_WEIGHTS = {
        'suspicious_domains': 0.3,
        'encrypted_flows': 0.3,
        'unauthorized_uploads': 0.4
    }
    BEHAVIOR_ANALYSIS_WEIGHTS = {
        'unusual_activity': 0.3,
        'policy_violations': 0.3,
        'access_anomalies': 0.4
    }
    ORG_RISK_WEIGHT = 0.2
    
    # Risk Scoring Configuration
    BASE_RISK_SCORE = 50
    RISK_SCORE_MAX = 100
    RISK_SCORE_MIN = 10
    HIGH_RISK_THRESHOLD = 70
    MEDIUM_RISK_THRESHOLD = 40
    
    # Compliance Configuration
    BASE_COMPLIANCE_SCORE = 70
    COMPLIANCE_DEPTH_MULTIPLIERS = {
        'Basic': 0.8,
        'Standard': 1.0,
        'Deep': 1.2,
        'Comprehensive': 1.4
    }
    
    # Rate Limiting
    RATE_LIMIT_WINDOW_MINUTES = 1
    RATE_LIMIT_REQUESTS = 10
    
    # Hashing Configuration
    HASH_ALGORITHM = 'sha256'
    SALT_LENGTH = 16  # bytes
    
    # Logging
    LOG_LEVEL = 'INFO'
    LOG_DIR = 'logs'
    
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