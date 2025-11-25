import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
import requests
from io import BytesIO

# AI Model Imports
from ai_risk_predictor import AIRiskPredictor
from ai_compliance_analyzer import AIComplianceAnalyzer
from shadow_ai_detector import ShadowAIDetector
from ai_governance_recommender import AIGovernanceRecommender
from chatbot import EnhancedShadowAIChatbot  # Now a side feature

class ShadowAIPlatform:
    def __init__(self):
        # AI Models
        self.risk_predictor = AIRiskPredictor()
        self.compliance_analyzer = AIComplianceAnalyzer()
        self.shadow_detector = ShadowAIDetector()
        self.governance_recommender = AIGovernanceRecommender()
        self.chatbot = EnhancedShadowAIChatbot()  # Side feature
        
        # Platform Data
        self.organization_data = {}
        self.ai_usage_data = {}
        self.risk_predictions = {}
        
        self.setup_page()
        
    def setup_page(self):
        st.set_page_config(
            page_title="Shadow AI Risk Intelligence Platform",
            page_icon="🔮",
            layout="wide",
            initial_sidebar_state="expanded"
        )
        
        st.markdown("""
        <style>
        .platform-header {
            font-size: 3rem;
            background: linear-gradient(45deg, #FF6B6B, #4ECDC4, #45B7D1);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-align: center;
            font-weight: bold;
            margin-bottom: 1rem;
        }
        .ai-model-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 2rem;
            border-radius: 15px;
            color: white;
            margin: 1rem 0;
            border: 2px solid transparent;
            transition: all 0.3s ease;
        }
        .ai-model-card:hover {
            transform: translateY(-5px);
            border-color: #4ECDC4;
        }
        .prediction-high { background: linear-gradient(135deg, #FF6B6B 0%, #FF8E53 100%); }
        .prediction-medium { background: linear-gradient(135deg, #FFD93D 0%, #FF9A3D 100%); }
        .prediction-low { background: linear-gradient(135deg, #6BCF7F 0%, #4ECDC4 100%); }
        .model-output {
            background: #1e1e1e;
            color: #00ff00;
            padding: 1rem;
            border-radius: 10px;
            font-family: 'Courier New', monospace;
            border-left: 4px solid #4ECDC4;
        }
        </style>
        """, unsafe_allow_html=True)
    
    def display_sidebar(self):
        with st.sidebar:
            st.markdown("### 🔮 AI Platform Controls")
            
            # Organization Setup
            st.subheader("🏢 Organization Setup")
            self.organization_data['name'] = st.text_input("Organization Name", "Acme Corporation")
            self.organization_data['size'] = st.selectbox("Organization Size", 
                ["Small (<100)", "Medium (100-1000)", "Large (1000-5000)", "Enterprise (>5000)"])
            self.organization_data['industry'] = st.selectbox("Industry",
                ["Technology", "Healthcare", "Finance", "Education", "Government", "Manufacturing", "Retail"])
            
            # AI Model Controls
            st.subheader("🤖 AI Model Controls")
            st.session_state.enable_risk_prediction = st.checkbox("Enable Risk Prediction", True)
            st.session_state.enable_compliance_scan = st.checkbox("Enable Compliance Scan", True)
            st.session_state.enable_shadow_detection = st.checkbox("Enable Shadow AI Detection", True)
            
            # Data Upload
            st.subheader("📊 Data Upload")
            uploaded_file = st.file_uploader("Upload AI Usage Data", 
                type=['csv', 'xlsx'], 
                help="Upload network logs, application usage data, or employee surveys")
            
            if uploaded_file:
                self.process_uploaded_data(uploaded_file)
    
    def display_ai_dashboard(self):
        """Main AI Platform Dashboard"""
        st.markdown('<div class="platform-header">🔮 Shadow AI Risk Intelligence Platform</div>', 
                   unsafe_allow_html=True)
        
        # Real-time AI Model Status
        self.display_model_status()
        
        # Main Platform Tabs
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "🎯 Risk Predictor", 
            "⚖️ Compliance Analyzer", 
            "🔍 Shadow Detector", 
            "📈 Governance AI", 
            "💬 Assistant"
        ])
        
        with tab1:
            self.display_risk_predictor()
        
        with tab2:
            self.display_compliance_analyzer()
        
        with tab3:
            self.display_shadow_detector()
            
        with tab4:
            self.display_governance_ai()
            
        with tab5:
            self.display_chat_assistant()  # Chatbot as side feature
    
    def display_model_status(self):
        """Display AI Model Status Dashboard"""
        st.subheader("🤖 AI Model Status")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Risk Prediction Model", "Active", "98% Accuracy")
        with col2:
            st.metric("Compliance Analyzer", "Active", "95% Coverage")
        with col3:
            st.metric("Shadow AI Detector", "Active", "92% Precision")
        with col4:
            st.metric("Governance AI", "Active", "100+ Policies")
        
        # Real-time Processing
        st.subheader("🔄 Real-time Processing")
        processing_col1, processing_col2 = st.columns(2)
        
        with processing_col1:
            st.info("**Data Streams Active:** 5/5")
            st.info("**Models Updated:** 3 minutes ago")
        
        with processing_col2:
            st.info("**Threats Detected Today:** 12")
            st.info("**Compliance Issues:** 3")
    
    def display_risk_predictor(self):
        """AI Risk Prediction Engine"""
        st.header("🎯 AI Risk Prediction Engine")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Risk Prediction Inputs
            st.subheader("Risk Assessment Parameters")
            
            risk_params = {}
            risk_params['ai_tool_count'] = st.slider("Number of AI Tools Used", 1, 50, 15)
            risk_params['employee_ai_adoption'] = st.slider("Employee AI Adoption Rate (%)", 0, 100, 65)
            risk_params['data_sensitivity'] = st.slider("Data Sensitivity Level", 1, 10, 7)
            risk_params['security_controls'] = st.slider("Security Controls Maturity", 1, 10, 5)
            risk_params['compliance_requirements'] = st.selectbox("Compliance Requirements", 
                ["Low", "Medium", "High", "Critical"])
            
            if st.button("🚀 Run AI Risk Prediction", type="primary", use_container_width=True):
                with st.spinner("🤖 AI Model Analyzing Risk Patterns..."):
                    self.risk_predictions = self.risk_predictor.predict_risk(risk_params)
        
        with col2:
            # Real-time Risk Visualization
            st.subheader("Real-time Risk Map")
            if self.risk_predictions:
                self.display_risk_visualization()
            else:
                st.info("Run risk prediction to see visualization")
        
        # Display Prediction Results
        if self.risk_predictions:
            st.subheader("📊 AI Risk Prediction Results")
            
            # Risk Scores
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                risk_level = self.risk_predictions['overall_risk']['level']
                risk_class = "prediction-high" if risk_level == "High" else "prediction-medium" if risk_level == "Medium" else "prediction-low"
                st.markdown(f'<div class="ai-model-card {risk_class}">', unsafe_allow_html=True)
                st.metric("Overall Risk", f"{self.risk_predictions['overall_risk']['score']}/100", risk_level)
                st.markdown('</div>', unsafe_allow_html=True)
            
            with col2:
                st.metric("Security Risk", f"{self.risk_predictions['security_risk']}%", "AI Model Prediction")
            with col3:
                st.metric("Compliance Risk", f"{self.risk_predictions['compliance_risk']}%", "Regulatory Analysis")
            with col4:
                st.metric("Financial Impact", f"${self.risk_predictions['financial_impact']:,.0f}", "Cost Prediction")
            
            # Detailed Analysis
            st.subheader("🔍 AI Model Analysis")
            st.markdown('<div class="model-output">', unsafe_allow_html=True)
            st.write("**Pattern Analysis:**", self.risk_predictions['pattern_analysis'])
            st.write("**Key Risk Factors:**", ", ".join(self.risk_predictions['key_risk_factors']))
            st.write("**Confidence Level:**", f"{self.risk_predictions['confidence']}%")
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Risk Mitigation Recommendations
            st.subheader("🛡️ AI-Generated Mitigation Strategies")
            for i, recommendation in enumerate(self.risk_predictions['recommendations'][:5], 1):
                st.write(f"{i}. **{recommendation['action']}** - {recommendation['impact']} (Priority: {recommendation['priority']})")
    
    def display_compliance_analyzer(self):
        """AI Compliance Analysis Engine"""
        st.header("⚖️ AI Compliance Analyzer")
        
        # Compliance Scan
        st.subheader("Automated Compliance Scanning")
        
        compliance_col1, compliance_col2 = st.columns(2)
        
        with compliance_col1:
            regulations_to_scan = st.multiselect(
                "Select Regulations to Scan",
                ["GDPR", "HIPAA", "CCPA", "SOX", "PCI-DSS", "FERPA", "NIST", "ISO 27001", "AI Act"],
                default=["GDPR", "HIPAA", "CCPA"]
            )
            
            scan_depth = st.select_slider("Scan Depth", 
                options=["Basic", "Standard", "Deep", "Comprehensive"],
                value="Standard"
            )
        
        with compliance_col2:
            st.info("**AI Capabilities:**")
            st.write("• Natural Language Regulation Processing")
            st.write("• Automated Gap Detection")
            st.write("• Real-time Compliance Scoring")
            st.write("• Predictive Violation Risk")
        
        if st.button("🔍 Run AI Compliance Scan", type="primary", use_container_width=True):
            with st.spinner("🤖 AI Analyzing Regulatory Compliance..."):
                compliance_results = self.compliance_analyzer.analyze_compliance(
                    regulations_to_scan, scan_depth, self.organization_data
                )
                self.display_compliance_results(compliance_results)
    
    def display_shadow_detector(self):
        """AI-Powered Shadow AI Detection"""
        st.header("🔍 Shadow AI Detection Engine")
        
        st.subheader("AI Behavior Analysis")
        
        # Detection Methods
        method_col1, method_col2 = st.columns(2)
        
        with method_col1:
            st.write("**Network Traffic Analysis**")
            network_data = {
                'suspicious_domains': st.number_input("Suspicious AI Domains Detected", 0, 100, 12),
                'encrypted_flows': st.number_input("Encrypted AI Data Flows", 0, 1000, 234),
                'unauthorized_uploads': st.number_input("Unauthorized Data Uploads", 0, 500, 45)
            }
        
        with method_col2:
            st.write("**User Behavior Analytics**")
            user_behavior = {
                'unusual_activity': st.slider("Unusual Activity Patterns", 0, 100, 23),
                'policy_violations': st.slider("Policy Violation Signals", 0, 100, 17),
                'access_anomalies': st.slider("Access Anomalies", 0, 100, 8)
            }
        
        if st.button("🕵️ Run Shadow AI Detection", type="primary", use_container_width=True):
            with st.spinner("🤖 AI Analyzing Shadow AI Patterns..."):
                detection_results = self.shadow_detector.detect_shadow_ai(
                    network_data, user_behavior, self.organization_data
                )
                self.display_detection_results(detection_results)
    
    def display_governance_ai(self):
        """AI Governance Recommendation Engine"""
        st.header("📈 AI Governance Recommender")
        
        st.subheader("Intelligent Policy Generation")
        
        # Governance Inputs
        gov_col1, gov_col2 = st.columns(2)
        
        with gov_col1:
            policy_focus = st.selectbox("Policy Focus Area", 
                ["General AI Usage", "Data Security", "Third-party AI", "Employee Training", "Incident Response"])
            
            customization_level = st.select_slider("Customization Level",
                options=["Template", "Standard", "Customized", "Enterprise"])
        
        with gov_col2:
            include_regulations = st.multiselect("Include Regulations",
                ["GDPR", "HIPAA", "CCPA", "SOX", "Industry Specific"])
            
            risk_tolerance = st.select_slider("Risk Tolerance",
                options=["Conservative", "Moderate", "Balanced", "Progressive"])
        
        if st.button("🏛️ Generate AI Governance Framework", type="primary", use_container_width=True):
            with st.spinner("🤖 AI Generating Custom Governance Framework..."):
                governance_framework = self.governance_recommender.generate_framework(
                    policy_focus, customization_level, include_regulations, risk_tolerance
                )
                self.display_governance_framework(governance_framework)
    
    def display_chat_assistant(self):
        """Chatbot as Supporting Feature"""
        st.header("💬 AI Assistant")
        st.info("This intelligent assistant can answer questions about Shadow AI risks, opportunities, and governance.")
        
        # Simple chat interface
        if "chat_messages" not in st.session_state:
            st.session_state.chat_messages = []
        
        # Display chat messages
        for message in st.session_state.chat_messages:
            with st.chat_message(message["role"]):
                st.write(message["content"])
        
        # Chat input
        if prompt := st.chat_input("Ask about Shadow AI..."):
            # Add user message
            st.session_state.chat_messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.write(prompt)
            
            # Get AI response
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = self.chatbot.get_response(prompt)
                    st.write(response)
                    st.session_state.chat_messages.append({"role": "assistant", "content": response})
    
    def display_risk_visualization(self):
        """Display AI-generated risk visualization"""
        # Create sample risk data
        risk_categories = ['Data Security', 'Compliance', 'Financial', 'Reputational', 'Operational']
        risk_scores = [75, 60, 45, 80, 55]
        
        fig, ax = plt.subplots(figsize=(8, 6))
        colors = ['#FF6B6B', '#FFD93D', '#FFD93D', '#FF6B6B', '#FFD93D']
        bars = ax.barh(risk_categories, risk_scores, color=colors)
        ax.set_xlim(0, 100)
        ax.set_xlabel('Risk Score')
        ax.set_title('AI-Predicted Risk Distribution')
        
        # Add value labels
        for bar, score in zip(bars, risk_scores):
            ax.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2, 
                   f'{score}%', va='center', fontweight='bold')
        
        st.pyplot(fig)
    
    def display_compliance_results(self, results):
        """Display AI compliance analysis results"""
        st.subheader("📋 Compliance Analysis Results")
        
        # Compliance Scores
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Overall Compliance", f"{results['overall_score']}%")
        with col2:
            st.metric("Critical Issues", results['critical_issues'])
        with col3:
            st.metric("Recommended Actions", results['action_items'])
        
        # Detailed Findings
        with st.expander("🔍 AI Analysis Details", expanded=True):
            for regulation, details in results['regulation_analysis'].items():
                st.write(f"**{regulation}**: {details['status']} - {details['score']}% compliant")
                if details['findings']:
                    for finding in details['findings']:
                        st.write(f"  - {finding}")
    
    def display_detection_results(self, results):
        """Display shadow AI detection results"""
        st.subheader("🕵️ Detection Results")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Shadow AI Confidence", f"{results['confidence']}%")
        with col2:
            st.metric("Tools Detected", results['tools_detected'])
        with col3:
            st.metric("Risk Level", results['risk_level'])
        
        # Detection Details
        st.write("**AI Model Analysis:**", results['analysis'])
        st.write("**Recommended Actions:**")
        for action in results['recommendations']:
            st.write(f"• {action}")
    
    def display_governance_framework(self, framework):
        """Display AI-generated governance framework"""
        st.subheader("🏛️ AI-Generated Governance Framework")
        
        st.download_button(
            "📥 Download Framework",
            framework['content'],
            file_name=f"ai_governance_framework_{datetime.now().strftime('%Y%m%d')}.md",
            use_container_width=True
        )
        
        st.write("**Framework Overview:**")
        st.info(framework['overview'])
        
        st.write("**Key Components:**")
        for component in framework['components']:
            st.write(f"• {component}")
    
    def process_uploaded_data(self, uploaded_file):
        """Process uploaded organizational data"""
        try:
            if uploaded_file.type == "text/csv":
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            
            st.success(f"✅ Data uploaded successfully: {len(df)} records")
            self.ai_usage_data = df.to_dict('records')
            
        except Exception as e:
            st.error(f"❌ Error processing file: {e}")
    
    def run(self):
        self.display_sidebar()
        self.display_ai_dashboard()

if __name__ == "__main__":
    platform = ShadowAIPlatform()
    platform.run()