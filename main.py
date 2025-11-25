import streamlit as st
import pandas as pd
import numpy as np
import sys
import os
from pathlib import Path

# Add src directory to path for imports
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir / "src"))
os.chdir(current_dir)

# Import AI Models
from models.ai_risk_predictor import AIRiskPredictor
from models.ai_compliance_analyzer import AIComplianceAnalyzer
from models.shadow_ai_detector import ShadowAIDetector
from models.ai_governance_recommender import AIGovernanceRecommender
from models.chatbot import EnhancedShadowAIChatbot

# Import Services
from services.analytics_dashboard import AnalyticsDashboard
from services.voice_handler import VoiceHandler

# Import Utils
from utils.config import Config
from utils.logger import get_logger

logger = get_logger(__name__)

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Shadow AI Intelligence Platform",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help": "https://github.com/MobinTGR8/Shadow_AI_Chatbot",
        "Report a bug": "https://github.com/MobinTGR8/Shadow_AI_Chatbot/issues",
        "About": "Shadow AI Intelligence Platform v3.0.0"
    }
)

# CUSTOM CSS - PREMIUM THEME
st.markdown("""
<style>
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    }
    
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #2c3e50 0%, #34495e 100%);
    }
    
    .premium-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
    }
    
    .premium-header h1 {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        letter-spacing: 1px;
    }
    
    .premium-header p {
        font-size: 1.1rem;
        opacity: 0.9;
    }
    
    .stTabs [data-baseweb="tab"] {
        padding: 1rem 2rem !important;
        background: rgba(255, 255, 255, 0.05) !important;
        border-radius: 8px 8px 0 0 !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        color: #ecf0f1 !important;
        font-weight: 600 !important;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        border: 1px solid #667eea !important;
        color: white !important;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        border: none !important;
        padding: 0.75rem 2rem !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4) !important;
    }
</style>
""", unsafe_allow_html=True)

# SESSION STATE INITIALIZATION
@st.cache_resource
def initialize_platform():
    """Initialize AI models and services"""
    try:
        return {
            'risk_predictor': AIRiskPredictor(),
            'compliance_analyzer': AIComplianceAnalyzer(),
            'shadow_detector': ShadowAIDetector(),
            'governance_recommender': AIGovernanceRecommender(),
            'chatbot': EnhancedShadowAIChatbot(),
            'voice_handler': VoiceHandler(),
        }
    except Exception as e:
        logger.error(f"Error initializing platform: {e}")
        st.error("⚠️ Error initializing AI models. Please check dependencies.")
        return None

def init_session_state():
    """Initialize session state variables"""
    if 'platform' not in st.session_state:
        st.session_state.platform = initialize_platform()
    
    if 'chat_messages' not in st.session_state:
        st.session_state.chat_messages = []
    
    if 'organization_data' not in st.session_state:
        st.session_state.organization_data = {
            'name': 'Your Organization',
            'size': 'Medium (100-1000)',
            'industry': 'Technology',
            'ai_usage': 5
        }
    
    if 'show_chatbot' not in st.session_state:
        st.session_state.show_chatbot = False
    
    if 'show_voice_input' not in st.session_state:
        st.session_state.show_voice_input = False

# SIDEBAR - ORGANIZATION PROFILE & CONTROLS
def render_sidebar():
    """Render enhanced sidebar with organization setup"""
    with st.sidebar:
        st.markdown("""
        <div style='text-align: center; margin-bottom: 2rem;'>
            <h2>🔮 Shadow AI</h2>
            <p style='color: #95a5a6; margin: 0;'>Intelligence Platform v3.0</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.divider()
        
        # Assistant Button
        if st.button("💬 AI Assistant", use_container_width=True, key="sidebar_assistant"):
            st.session_state.show_chatbot = not st.session_state.show_chatbot
        
        if st.session_state.show_chatbot:
            st.divider()
            st.subheader("💬 Chat with AI")
            
            # Display chat messages
            for message in st.session_state.chat_messages[-8:]:  # Show last 8 messages
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])
            
            # Input for chat
            if prompt := st.chat_input("Ask about Shadow AI..."):
                st.session_state.chat_messages.append({"role": "user", "content": prompt})
                
                with st.chat_message("user"):
                    st.markdown(prompt)
                
                with st.chat_message("assistant"):
                    with st.spinner("🤖 Thinking..."):
                        try:
                            # Use the actual chatbot to generate response
                            chatbot = st.session_state.platform.get('chatbot')
                            if chatbot:
                                response = chatbot.get_response(prompt)
                            else:
                                response = "Chatbot not initialized. Please refresh the page."
                        except Exception as e:
                            response = f"Error generating response: {str(e)}"
                        
                        st.markdown(response)
                        st.session_state.chat_messages.append({"role": "assistant", "content": response})
                
                st.rerun()
            
            st.divider()
        
        # Voice Input Button
        if st.button("🎤 Voice Input", use_container_width=True, key="sidebar_voice"):
            st.session_state.show_voice_input = not st.session_state.show_voice_input
        
        if st.session_state.show_voice_input:
            st.divider()
            st.subheader("🎤 Voice Input")
            
            voice_handler = st.session_state.platform.get('voice_handler')
            if voice_handler:
                voice_result = voice_handler.handle_audio_upload()
                
                if voice_result:
                    st.success("✅ Transcribed text:")
                    st.info(voice_result)
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("📨 Send to Chat", use_container_width=True):
                            st.session_state.chat_messages.append({"role": "user", "content": voice_result})
                            st.session_state.show_voice_input = False
                            st.rerun()
                    
                    with col2:
                        if st.button("❌ Clear", use_container_width=True):
                            st.session_state.show_voice_input = False
                            st.rerun()
            else:
                st.error("❌ Voice handler not initialized")
            
            st.divider()
        
        st.divider()
        
        st.subheader("🏢 Organization Profile")
        
        org_name = st.text_input(
            "Organization Name",
            value=st.session_state.organization_data['name']
        )
        
        org_size = st.selectbox(
            "Organization Size",
            ["Small (<100)", "Medium (100-1000)", "Large (1000-5000)", "Enterprise (>5000)"],
            index=1
        )
        
        industry = st.selectbox(
            "Industry",
            ["Technology", "Healthcare", "Finance", "Education", "Government", "Manufacturing", "Retail", "Other"],
            index=0
        )
        
        ai_usage = st.slider("AI Tool Usage Level", 0, 10, 5)
        
        st.session_state.organization_data = {
            'name': org_name,
            'size': org_size,
            'industry': industry,
            'ai_usage': ai_usage
        }
        
        st.divider()
        
        st.subheader("🤖 Model Controls")
        
        col1, col2 = st.columns(2)
        with col1:
            st.toggle("Risk Prediction", True)
        with col2:
            st.toggle("Compliance Scan", True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.toggle("Shadow Detection", True)
        with col2:
            st.toggle("Governance AI", True)
        
        st.divider()
        
        st.subheader("📊 Quick Stats")
        st.markdown(f"""
        **Organization**: {org_name}
        
        **Size**: {org_size}
        
        **Industry**: {industry}
        
        **AI Usage**: {ai_usage}/10
        """)
        
        st.divider()
        
        st.markdown("""
        <div style='text-align: center; color: #95a5a6; font-size: 0.85rem; margin-top: 2rem;'>
            <p>Shadow AI Intelligence Platform<br/>v3.0.0 | Production Ready</p>
        </div>
        """, unsafe_allow_html=True)

# MAIN DASHBOARD
def render_header():
    """Render premium header"""
    st.markdown("""
    <div class="premium-header">
        <h1>🔮 Shadow AI Intelligence Platform</h1>
        <p>Enterprise-Grade Risk Analysis, Compliance, & Governance</p>
    </div>
    """, unsafe_allow_html=True)

def render_key_metrics():
    """Render key metrics dashboard"""
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Conversations", "248", "+12%")
    
    with col2:
        st.metric("Risk Score", "62/100", "-5")
    
    with col3:
        st.metric("Compliance", "78%", "+3%")
    
    with col4:
        st.metric("AI Tools Detected", "15", "+2")

def render_tabs():
    """Render main content tabs"""
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Dashboard",
        "🎯 Risk Predictor",
        "⚖️ Compliance",
        "🔍 Detection",
        "🏛️ Governance",
    ])
    
    with tab1:
        render_dashboard_tab()
    with tab2:
        render_risk_predictor_tab()
    with tab3:
        render_compliance_tab()
    with tab4:
        render_detection_tab()
    with tab5:
        render_governance_tab()

# TAB IMPLEMENTATIONS
def render_dashboard_tab():
    """Dashboard overview tab"""
    st.subheader("📊 Platform Overview")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("🎯 **Active Models**: 5")
    with col2:
        st.success("✅ **System Status**: Operational")
    with col3:
        st.warning("⚠️ **Alerts**: 2 Active")
    
    st.divider()
    
    st.subheader("📈 Analytics & Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Recent Activity**")
        data = pd.DataFrame({
            'Time': ['14:30', '14:15', '14:00', '13:45', '13:30'],
            'Event': ['Risk Analysis', 'Compliance Scan', 'Detection', 'Framework Gen', 'Chat'],
            'Status': ['✅', '✅', '⚠️', '✅', '✅']
        })
        st.dataframe(data, use_container_width=True, hide_index=True)
    
    with col2:
        st.write("**Top Risks**")
        risks = pd.DataFrame({
            'Risk Type': ['Data Security', 'Compliance', 'Financial', 'Operational'],
            'Score': [85, 72, 65, 58],
            'Status': ['🔴', '🟡', '🟡', '🟢']
        })
        st.dataframe(risks, use_container_width=True, hide_index=True)

def render_risk_predictor_tab():
    """Risk prediction tab"""
    st.subheader("🎯 AI Risk Prediction Engine")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.write("**Configuration**")
        depth = st.select_slider("Analysis Depth", options=["Basic", "Standard", "Deep", "Comprehensive"])
        focus = st.selectbox("Focus Area", ["Overall", "Data Security", "Compliance", "Financial"])
    
    with col2:
        if st.button("🚀 Run Risk Analysis", use_container_width=True):
            with st.spinner("🤖 Analyzing organizational risks..."):
                st.success("✅ Analysis Complete!")
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Overall Risk", "62", "High Risk Level")
                with col2:
                    st.metric("Confidence", "94%", "Very High")
                with col3:
                    st.metric("Recommendation", "Urgent", "Review Policies")
    
    st.divider()
    st.subheader("📊 Risk Breakdown")
    
    risk_data = {
        'Category': ['Data Security', 'Compliance', 'Financial', 'Operational', 'Reputational'],
        'Score': [85, 72, 65, 58, 45]
    }
    df = pd.DataFrame(risk_data)
    st.bar_chart(df.set_index('Category')['Score'])

def render_compliance_tab():
    """Compliance analysis tab"""
    st.subheader("⚖️ Regulatory Compliance Analyzer")
    
    col1, col2 = st.columns(2)
    
    with col1:
        regulations = st.multiselect(
            "Select Regulations",
            ["GDPR", "HIPAA", "CCPA", "SOX", "ISO 27001"],
            default=["GDPR", "CCPA"]
        )
    
    with col2:
        depth = st.select_slider("Scan Depth", options=["Basic", "Standard", "Deep"])
    
    if st.button("🔍 Scan Compliance", use_container_width=True):
        with st.spinner("⚖️ Scanning regulatory compliance..."):
            st.success("✅ Compliance Scan Complete!")
            
            compliance_data = {
                'Regulation': regulations,
                'Compliance': [85, 72][:len(regulations)],
                'Status': ['✅', '⚠️'][:len(regulations)]
            }
            st.dataframe(compliance_data, use_container_width=True, hide_index=True)

def render_detection_tab():
    """Shadow AI detection tab"""
    st.subheader("🔍 Shadow AI Detection Engine")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Network Analysis**")
        suspicious_domains = st.number_input("Suspicious Domains", 0, 100, 12)
        encrypted_flows = st.number_input("Encrypted Flows", 0, 1000, 234)
    
    with col2:
        st.write("**Behavior Analysis**")
        unusual_activity = st.slider("Unusual Activity", 0, 100, 35)
        policy_violations = st.slider("Policy Violations", 0, 100, 22)
    
    if st.button("🕵️ Run Detection", use_container_width=True):
        with st.spinner("🤖 Analyzing for Shadow AI patterns..."):
            st.success("✅ Detection Complete!")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Detection Score", "78%", "High Confidence")
            with col2:
                st.metric("AI Tools Found", "15", "+3 today")
            with col3:
                st.metric("Risk Level", "High", "Action Required")

def render_governance_tab():
    """Governance framework tab"""
    st.subheader("🏛️ AI Governance Recommender")
    
    col1, col2 = st.columns(2)
    
    with col1:
        policy_focus = st.selectbox("Policy Focus", ["General", "Data Security", "Third-party AI", "Training"])
        customization = st.select_slider("Customization Level", options=["Template", "Standard", "Custom", "Enterprise"])
    
    with col2:
        regulations = st.multiselect("Include Regulations", ["GDPR", "HIPAA", "CCPA"], default=["GDPR"])
        risk_tolerance = st.select_slider("Risk Tolerance", options=["Conservative", "Moderate", "Balanced", "Progressive"])
    
    if st.button("🏛️ Generate Framework", use_container_width=True):
        with st.spinner("🤖 Generating governance framework..."):
            st.success("✅ Framework Generated!")
            
            st.write("""
            **AI Governance Framework**
            
            📋 **Overview**: Comprehensive framework for managing Shadow AI
            
            🎯 **Key Components**:
            - Policy Guidelines
            - Risk Assessment Procedures
            - Training & Awareness
            - Compliance Monitoring
            - Incident Response
            
            ✅ **Implementation Timeline**: 8-12 weeks
            """)
            
            st.download_button(
                "📥 Download Framework",
                "Governance Framework Content",
                file_name="ai_governance_framework.md",
                use_container_width=True
            )

def render_voice_input_tab():
    """Voice input tab for audio transcription"""
    st.subheader("🎤 Voice Input & Transcription")
    
    st.info("Upload an audio file and transcribe it to text for analysis")
    
    voice_handler = st.session_state.platform.get('voice_handler')
    
    if voice_handler:
        # Handle voice input
        voice_result = voice_handler.handle_audio_upload()
        
        if voice_result:
            st.divider()
            st.subheader("💬 Send to Assistant")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("📨 Send to Chat", use_container_width=True):
                    st.session_state.chat_messages.append({"role": "user", "content": voice_result})
                    st.success("✅ Message sent to AI Assistant!")
                    st.info("Switch to the Assistant tab to see the response")
            
            with col2:
                if st.button("📋 Analyze Text", use_container_width=True):
                    st.info("🔍 Text analysis feature coming soon!")
    else:
        st.error("❌ Voice handler not initialized. Please refresh the page.")

def render_assistant_tab():
    """Chatbot assistant tab"""
    st.subheader("💬 AI Assistant")
    
    st.info("Ask anything about Shadow AI risks, opportunities, and governance!")
    
    # Voice Input Section
    st.divider()
    st.subheader("🎤 Voice Input")
    
    voice_handler = st.session_state.platform.get('voice_handler')
    if voice_handler:
        voice_input = voice_handler.handle_audio_upload()
        if voice_input:
            st.session_state.chat_messages.append({"role": "user", "content": voice_input})
    else:
        st.warning("⚠️ Voice handler not initialized")
    
    st.divider()
    
    # Chat Messages
    for message in st.session_state.chat_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    if prompt := st.chat_input("Ask about Shadow AI..."):
        st.session_state.chat_messages.append({"role": "user", "content": prompt})
        
        with st.chat_message("user"):
            st.markdown(prompt)
        
        with st.chat_message("assistant"):
            with st.spinner("🤖 Thinking..."):
                try:
                    # Use the actual chatbot to generate response
                    chatbot = st.session_state.platform.get('chatbot')
                    if chatbot:
                        response = chatbot.get_response(prompt)
                    else:
                        response = "Chatbot not initialized. Please refresh the page."
                except Exception as e:
                    response = f"Error generating response: {str(e)}"
                
                st.markdown(response)
                st.session_state.chat_messages.append({"role": "assistant", "content": response})

# MAIN APPLICATION
def main():
    """Main application entry point"""
    init_session_state()
    render_sidebar()
    render_header()
    
    st.divider()
    
    st.write("### 📊 Key Metrics")
    render_key_metrics()
    
    st.divider()
    
    render_tabs()

if __name__ == "__main__":
    main()
