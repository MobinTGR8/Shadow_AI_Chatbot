# Shadow AI Intelligence Platform

## 🎯 Project Overview

The **Shadow AI Intelligence Platform** is an enterprise-grade AI-powered system designed to help organizations understand, detect, and manage Shadow AI—the unauthorized use of AI tools by employees. The platform provides comprehensive risk intelligence, compliance analysis, and governance recommendations through an intuitive Streamlit interface.

**Version**: 3.0.0  
**Status**: Production-Ready  
**Last Updated**: November 25, 2025

---

## ✨ Key Features

### 🤖 **Intelligent Conversational AI**
- Natural language understanding using TF-IDF vectorization
- Sentiment analysis with Hugging Face transformers
- Context-aware responses about Shadow AI risks and governance
- Multi-turn conversation support with history tracking

### 🔍 **AI Detection & Classification**
- **Shadow AI Detector**: Identifies unauthorized AI tool usage through network, behavior, and organizational risk analysis
- Machine learning-based classification with explainable scoring
- Real-time risk signal detection

### 📊 **Risk Intelligence & Prediction**
- **AI Risk Predictor**: ML-driven risk scoring using Random Forest models
- Organization-specific risk assessments based on size, industry, data sensitivity
- Quantified risk metrics (0-100 scale) with severity categories

### ✅ **Compliance Analysis**
- **AI Compliance Analyzer**: Supports major regulations:
  - GDPR (EU data protection)
  - HIPAA (Healthcare privacy)
  - CCPA (California privacy)
  - SOX (Financial compliance)
- Depth-based compliance scoring (basic, standard, comprehensive)
- Gap identification and recommendations

### 🏛️ **Governance Framework Generation**
- **AI Governance Recommender**: Auto-generates customized governance frameworks
- Policy recommendations, implementation plans, success metrics
- Customizable to different risk tolerances and policy focuses

### 📈 **Analytics & Insights**
- Real-time conversation analytics
- Engagement score calculation
- Topic distribution analysis
- Sentiment trend tracking
- Peak usage patterns

### 🎤 **Voice Input Support**
- Audio file upload and transcription
- Natural voice interaction support
- Audio sentiment analysis

### 🔐 **Enterprise Security**
- PBKDF2-HMAC password hashing with salt
- Rate limiting (10 requests/minute default)
- Audit logging to files
- Input sanitization and validation

---

## 🏗️ Architecture Overview

### Core Modules

| Module                         | Purpose                        | Type            |
| ------------------------------ | ------------------------------ | --------------- |
| `chatbot.py`                   | Enhanced conversational AI     | NLP             |
| `ai_risk_predictor.py`         | Risk prediction using ML       | ML              |
| `ai_compliance_analyzer.py`    | Regulatory compliance scanning | Rules-based     |
| `shadow_ai_detector.py`        | Unauthorized AI detection      | ML + Heuristics |
| `ai_governance_recommender.py` | Framework generation           | Template-based  |
| `security_manager.py`          | Security controls & validation | Utility         |
| `database.py`                  | SQLite conversation storage    | Data Layer      |
| `voice_handler.py`             | Audio processing               | Utility         |
| `risk_calculator.py`           | Risk scoring algorithms        | Utility         |
| `knowledge_base.py`            | AI governance knowledge base   | Data            |
| `analytics_dashboard.py`       | Metrics and insights           | Dashboard       |
| `config.py`                    | Centralized configuration      | Config          |
| `logger.py`                    | Logging framework              | Utility         |

### Technology Stack

- **Frontend**: Streamlit 2.2.0
- **ML/NLP**: Scikit-learn, Hugging Face Transformers, pandas, numpy
- **Data Storage**: SQLite
- **Visualization**: Plotly, Matplotlib, Seaborn
- **Security**: hashlib, secrets module
- **Logging**: Python logging module

---

## 📦 Installation & Setup

### Prerequisites
- Python 3.8+
- pip package manager
- Virtual environment (recommended)

### Step-by-Step Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd 2102064_Shadow_AI_Platform
   ```

2. **Create and activate virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation**:
   ```bash
   python -m py_compile *.py
   ```

---

## 🚀 Running the Platform

### Start the Streamlit Application
```bash
streamlit run main.py
```

The application will open in your browser at `http://localhost:8501`

### Command-Line Options
```bash
# Run with custom configuration
streamlit run main.py --logger.level=debug

# Run with custom port
streamlit run main.py --server.port 8502
```

---

## 📊 Using the Platform

### Main Dashboard
1. **Organization Setup** (Sidebar)
   - Enter organization name
   - Select organization size and industry
   - Configure AI model controls

2. **Risk Analysis Tab**
   - View risk predictions with severity indicators
   - See risk breakdown by category
   - Export risk reports

3. **AI Detection Tab**
   - Monitor for Shadow AI signals
   - View detection scores and signals
   - Review flagged activities

4. **Compliance Scan Tab**
   - Select regulations to scan against
   - Set scan depth (basic/standard/comprehensive)
   - Review compliance gaps and recommendations

5. **Governance Framework Tab**
   - Generate customized governance frameworks
   - Select policy focus areas
   - View implementation roadmaps

6. **Chatbot Tab**
   - Chat with AI about Shadow AI governance
   - Upload audio for voice interaction
   - View conversation analytics

### Example Queries
```
"What are the risks of Shadow AI in our organization?"
"How do we comply with GDPR when using AI?"
"What governance policies should we implement?"
"Detect unauthorized AI tools in our network"
```

---

## 🔧 Configuration

All configuration is centralized in `config.py`. Key settings:

```python
# Detection Thresholds
DETECTION_THRESHOLD = 0.75

# Risk Scoring
BASE_RISK_SCORE = 50
HIGH_RISK_THRESHOLD = 70
MEDIUM_RISK_THRESHOLD = 40

# Rate Limiting
RATE_LIMIT_WINDOW_MINUTES = 1
RATE_LIMIT_REQUESTS = 10

# Security
HASH_ALGORITHM = "pbkdf2_hmac_sha256"
SALT_LENGTH = 16
ITERATIONS = 100000

# Logging
LOG_LEVEL = "INFO"
DEBUG = False
```

For custom configurations, edit `config.py` and restart the application.

---

## 📚 API Reference

### Chat Interface
```python
from chatbot import EnhancedShadowAIChatbot

chatbot = EnhancedShadowAIChatbot()
response = chatbot.get_response("What is Shadow AI?")
analytics = chatbot.get_conversation_analytics()
```

### Risk Prediction
```python
from ai_risk_predictor import AIRiskPredictor

predictor = AIRiskPredictor()
risk_data = {
    "org_size": "large",
    "industry": "technology",
    "ai_usage": 7,
    "data_sensitivity": "high"
}
prediction = predictor.predict_risk(risk_data)
```

### Compliance Analysis
```python
from ai_compliance_analyzer import AIComplianceAnalyzer

analyzer = AIComplianceAnalyzer()
result = analyzer.analyze_compliance(
    regulations=["GDPR", "CCPA"],
    scan_depth="comprehensive",
    organization_data={...}
)
```

### Shadow AI Detection
```python
from shadow_ai_detector import ShadowAIDetector

detector = ShadowAIDetector()
detection_result = detector.detect_shadow_ai(
    network_activity={...},
    user_behavior={...},
    organization_profile={...}
)
```

---

## 🛡️ Security Features

### Password Hashing
- Algorithm: PBKDF2-HMAC-SHA256
- Iterations: 100,000
- Salt Length: 16 bytes (random)
- **Security Level**: Production-grade

### Rate Limiting
- Time-window based (configurable)
- Default: 10 requests/minute per user
- Automatic cleanup of expired entries
- Per-action tracking

### Audit Logging
- All security events logged to `logs/security_audit.log`
- Timestamp and context preserved
- Separate audit trail for compliance

### Input Validation
- Sanitization of user inputs
- File type validation
- Size limits enforcement
- Domain allowlist for API calls

---

## 📋 Database Schema

### Conversations Table
```sql
CREATE TABLE conversations (
    id INTEGER PRIMARY KEY,
    user_input TEXT,
    chatbot_response TEXT,
    sentiment REAL,
    timestamp DATETIME,
    intent TEXT
)
```

### Feedback Table
```sql
CREATE TABLE feedback (
    id INTEGER PRIMARY KEY,
    conversation_id INTEGER,
    rating INTEGER,
    comment TEXT,
    timestamp DATETIME
)
```

---

## 🧪 Testing

### Run Unit Tests
```bash
pytest test_chatbot.py -v
```

### Syntax Validation
```bash
python -m py_compile *.py
```

### Check for Errors
```bash
flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
```

---

## 📊 Recent Improvements (v2.2.0)

### ✅ Completed Enhancements
1. **Security Hardening**
   - PBKDF2-HMAC hashing with salt (vs. plain SHA256)
   - Real rate limiting implementation
   - Audit logging to files

2. **Code Quality**
   - Comprehensive type hints (40+ functions)
   - Specific exception handling (no bare `except:`)
   - Centralized configuration (45+ constants)
   - Full docstrings on major classes

3. **Performance**
   - TF-IDF vectorizer optimization (500 max features)
   - Sentiment analyzer initialization encapsulation
   - Memory-efficient conversation storage

4. **Maintainability**
   - Logging framework (logger.py)
   - Consistent error handling
   - Production-ready codebase

See `IMPROVEMENTS.md` for detailed changelog.

---

## 🚨 Troubleshooting

### Issue: Module not found errors
**Solution**: Ensure all dependencies are installed:
```bash
pip install -r requirements.txt --upgrade
```

### Issue: Database locked error
**Solution**: Check for background processes using the database:
```bash
lsof | grep shadow_ai.db  # macOS/Linux
tasklist | findstr "python"  # Windows
```

### Issue: Sentiment analyzer slow to load
**Solution**: First run downloads the model (~500MB). Subsequent runs use cache.

### Issue: Rate limiting blocking requests
**Solution**: Check the configured limit in `config.py`:
```python
RATE_LIMIT_REQUESTS = 10  # Increase if needed
```

---

## 📈 Performance Metrics

| Metric                | Value  | Notes                   |
| --------------------- | ------ | ----------------------- |
| Chatbot Response Time | <500ms | Average                 |
| Risk Prediction       | <1s    | Per organization        |
| Compliance Scan       | 1-5s   | Depends on depth        |
| Detection Analysis    | <2s    | Network data processing |
| Database Query        | <100ms | Typical                 |

---

## 🔄 Contributing

To contribute improvements:

1. Create a feature branch
2. Make changes with type hints and docstrings
3. Update tests in `test_chatbot.py`
4. Run syntax validation
5. Submit a pull request

---

## 📝 License

This project is proprietary. All rights reserved.

---

## 📞 Support

For issues, questions, or feedback:
- Review documentation in `IMPROVEMENTS.md`
- Check `logs/` directory for detailed error logs
- Verify configuration in `config.py`

---

## 🎓 Learning Resources

### Shadow AI & AI Governance
- NIST AI Risk Management Framework
- ISO/IEC 42001 (AI Management)
- Industry-specific AI governance guidelines

### Technical Resources
- [Streamlit Documentation](https://docs.streamlit.io)
- [Scikit-learn ML Documentation](https://scikit-learn.org)
- [Hugging Face Transformers](https://huggingface.co/transformers/)

---

## ✨ Acknowledgments

This platform integrates multiple open-source libraries and models:
- Streamlit for the dashboard framework
- Scikit-learn for machine learning
- Hugging Face Transformers for NLP
- Plotly for interactive visualizations

**Last Updated**: November 25, 2025  
**Platform Version**: 2.2.0  
**Status**: ✅ Production Ready
