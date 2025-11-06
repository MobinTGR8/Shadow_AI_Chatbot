import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from chatbot import EnhancedShadowAIChatbot
from voice_handler import VoiceHandler
from analytics_dashboard import AnalyticsDashboard
from risk_calculator import RiskCalculator
from database import ConversationDatabase
from security_manager import SecurityManager
import base64
from datetime import datetime
import json
import numpy as np

class ShadowAIChatbotApp:
    def __init__(self):
        self.chatbot = EnhancedShadowAIChatbot()
        self.voice_handler = VoiceHandler()
        self.analytics = AnalyticsDashboard(self.chatbot)
        self.risk_calculator = RiskCalculator()
        self.database = ConversationDatabase()
        self.security = SecurityManager()
        self.setup_page()
        
    def setup_page(self):
        st.set_page_config(
            page_title="Shadow AI Workplace Chatbot",
            page_icon="🤖",
            layout="wide",
            initial_sidebar_state="expanded"
        )
        
        st.markdown("""
        <style>
        .main-header {
            font-size: 2.5rem;
            color: #1f77b4;
            text-align: center;
            margin-bottom: 2rem;
            background: linear-gradient(45deg, #1f77b4, #2e86ab);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: bold;
        }
        .metric-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 1.5rem;
            border-radius: 15px;
            color: white;
            text-align: center;
            margin: 0.5rem;
        }
        .risk-indicator {
            padding: 0.5rem 1rem;
            border-radius: 25px;
            font-weight: bold;
            text-align: center;
            margin: 0.2rem;
        }
        .high-risk { background-color: #ff6b6b; color: white; }
        .medium-risk { background-color: #ffd93d; color: black; }
        .low-risk { background-color: #6bcf7f; color: white; }
        .feature-card {
            background: #f8f9fa;
            padding: 1rem;
            border-radius: 10px;
            border-left: 4px solid #1f77b4;
            margin: 0.5rem 0;
        }
        .sample-question {
            background: #e3f2fd;
            border: 1px solid #90caf9;
            border-radius: 8px;
            padding: 0.5rem 1rem;
            margin: 0.2rem 0;
            cursor: pointer;
            transition: all 0.3s;
        }
        .sample-question:hover {
            background: #bbdefb;
            transform: translateY(-2px);
        }
        .tutorial-box {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1.5rem;
            border-radius: 15px;
            margin: 1rem 0;
        }
        </style>
        """, unsafe_allow_html=True)
    
    def display_sidebar(self):
        with st.sidebar:
            st.title("🔮 Shadow AI Chatbot")
            st.markdown("---")
            
            # Quick Start Tutorial Button
            if st.button("🎓 Quick Start Tutorial", use_container_width=True):
                st.session_state.show_tutorial = True
                st.rerun()
            
            st.subheader("About Shadow AI")
            st.info("""
            Shadow AI refers to unauthorized AI tools used by employees 
            without organizational approval. This chatbot explores:
            - **Risks**: Security, compliance, data privacy
            - **Opportunities**: Productivity, innovation
            - **Governance**: Frameworks and best practices
            """)
            
            st.subheader("Input Methods")
            input_method = st.radio(
                "Choose input method:",
                ["Text", "Voice Upload", "File Analysis"]
            )
            st.session_state.input_method = input_method
            
            st.subheader("Quick Actions")
            col1, col2 = st.columns(2)
            with col1:
                if st.button("🔄 Clear Chat"):
                    st.session_state.messages = []
                    st.rerun()
            with col2:
                if st.button("📊 Analytics"):
                    st.session_state.show_analytics = True
                    st.rerun()
                
            if st.button("📄 Export Report", use_container_width=True):
                self.export_comprehensive_report()
    
    def show_welcome_tutorial(self):
        """Display interactive tutorial"""
        st.markdown('<div class="tutorial-box">', unsafe_allow_html=True)
        st.markdown("### 🎓 Welcome to Shadow AI Assistant!")
        st.markdown("""
        Here's what I can help you with:
        
        **1. 💬 Chat** - Ask questions about AI risks, opportunities, governance
        **2. 🎤 Voice Input** - Upload audio files for transcription  
        **3. 🔧 Tools** - Risk calculators, policy generators, compliance checkers
        **4. 📊 Analytics** - View conversation insights and trends
        
        *Get started by asking a question or trying our sample questions below!*
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Sample questions in a nice layout
        st.subheader("🚀 Try These Sample Questions:")
        self.display_sample_questions()
        
        if st.button("👍 Got it! Start Exploring"):
            st.session_state.show_tutorial = False
            st.rerun()
    
    def display_sample_questions(self):
        """Display clickable sample questions"""
        sample_questions = [
            "What is Shadow AI?",
            "What are the security risks of using unauthorized AI tools?",
            "How can AI improve workplace productivity?",
            "What governance frameworks exist for AI management?",
            "Tell me about compliance risks with Shadow AI",
            "How to create an AI usage policy?",
            "What are the benefits of Shadow AI?",
            "How to calculate AI risk for my organization?"
        ]
        
        # Create two columns for better layout
        col1, col2 = st.columns(2)
        
        for i, question in enumerate(sample_questions):
            with col1 if i % 2 == 0 else col2:
                if st.button(
                    f"💬 {question}",
                    key=f"sample_{i}",
                    use_container_width=True
                ):
                    # Store the question to auto-process
                    st.session_state.auto_question = question
                    st.rerun()
    
    def display_interactive_tools(self):
        """Display interactive risk assessment tools"""
        st.subheader("🔧 Interactive Tools")
        
        tab1, tab2, tab3, tab4 = st.tabs(["Risk Calculator", "Policy Generator", "Compliance Checker", "ROI Analyzer"])
        
        with tab1:
            self.display_risk_calculator()
        
        with tab2:
            self.display_policy_generator()
        
        with tab3:
            self.display_compliance_checker()
            
        with tab4:
            self.display_roi_analyzer()
    
    def display_risk_calculator(self):
        """Interactive risk assessment calculator"""
        st.write("### 🎯 Organizational Risk Assessment")
        
        with st.expander("ℹ️ How to use this calculator", expanded=False):
            st.info("""
            **Instructions:**
            - Select your organization size and industry
            - Estimate your current AI tool usage
            - Choose your data sensitivity level
            - Click calculate to get your risk score and recommendations
            """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            org_size = st.selectbox("Organization Size", 
                                   ["Small (<100)", "Medium (100-1000)", "Large (1000-5000)", "Enterprise (>5000)"])
            industry = st.selectbox("Industry", 
                                   ["Technology", "Healthcare", "Finance", "Education", "Government", "Other"])
        
        with col2:
            ai_usage = st.slider("Estimated AI Tool Usage (%)", 0, 100, 50,
                               help="Percentage of employees using AI tools regularly")
            data_sensitivity = st.selectbox("Data Sensitivity Level", 
                                          ["Low (Public)", "Medium (Internal)", "High (Confidential)", "Critical (Regulated)"])
        
        if st.button("Calculate Risk Score", type="primary", use_container_width=True):
            with st.spinner("🔍 Analyzing your organization's risk profile..."):
                try:
                    risk_score, risk_level, recommendations = self.risk_calculator.calculate_comprehensive_risk(
                        org_size, industry, ai_usage, data_sensitivity
                    )
                    
                    # Display risk score
                    st.success("✅ Risk assessment completed!")
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Risk Score", f"{risk_score}/100")
                    with col2:
                        risk_color = "high-risk" if risk_level == "High" else "medium-risk" if risk_level == "Medium" else "low-risk"
                        st.markdown(f'<div class="{risk_color}">{risk_level} Risk</div>', unsafe_allow_html=True)
                    with col3:
                        priority = "Immediate" if risk_level == "High" else "Monitor" if risk_level == "Medium" else "Low"
                        st.metric("Priority", priority)
                    
                    # Display recommendations
                    st.subheader("🎯 Recommended Actions")
                    for i, rec in enumerate(recommendations[:3], 1):
                        st.write(f"**{i}.** {rec}")
                        
                except Exception as e:
                    st.error(f"⚠️ Error calculating risk score: {str(e)}")
                    st.info("Please try again with different inputs.")
    
    def display_policy_generator(self):
        """AI Policy Generator"""
        st.write("### 📝 AI Policy Generator")
        
        with st.expander("ℹ️ About Policy Generation", expanded=False):
            st.info("""
            **Generate customized AI usage policies for your organization:**
            - Based on industry best practices
            - Customizable for your specific needs
            - Compliance-ready templates
            """)
        
        policy_type = st.selectbox("Policy Type", 
                                  ["General AI Usage", "Data Security", "Third-party Tools", "Compliance Framework"])
        
        company_name = st.text_input("Company Name", placeholder="Enter your company name")
        industry = st.selectbox("Industry for Policy", 
                               ["Technology", "Healthcare", "Finance", "Education", "General Business"])
        
        if st.button("Generate Policy Template", type="primary", use_container_width=True):
            if not company_name:
                st.warning("⚠️ Please enter your company name to generate a policy.")
                return
                
            with st.spinner("📄 Generating your customized policy..."):
                try:
                    policy = self.risk_calculator.generate_policy_template(policy_type, company_name, industry)
                    st.success("✅ Policy generated successfully!")
                    st.text_area("Generated Policy Template", policy, height=300)
                    
                    st.download_button(
                        "📥 Download Policy",
                        policy,
                        file_name=f"ai_policy_{company_name}_{datetime.now().strftime('%Y%m%d')}.txt",
                        use_container_width=True
                    )
                except Exception as e:
                    st.error(f"⚠️ Error generating policy: {str(e)}")
    
    def display_compliance_checker(self):
        """Compliance Requirements Checker"""
        st.write("### ⚖️ Compliance Checker")
        
        with st.expander("ℹ️ About Compliance Checking", expanded=False):
            st.info("""
            **Check regulatory requirements for:**
            - GDPR (General Data Protection Regulation)
            - HIPAA (Health Insurance Portability and Accountability Act)
            - CCPA (California Consumer Privacy Act)
            - SOX (Sarbanes-Oxley Act)
            - And other regulations
            """)
        
        regulations = st.multiselect(
            "Select Applicable Regulations",
            ["GDPR", "CCPA", "HIPAA", "SOX", "PCI-DSS", "FERPA", "NIST", "ISO 27001"],
            default=["GDPR", "CCPA"]
        )
        
        if st.button("Check Compliance", type="primary", use_container_width=True):
            if not regulations:
                st.warning("⚠️ Please select at least one regulation to check.")
                return
                
            with st.spinner("🔍 Analyzing compliance requirements..."):
                try:
                    compliance_report = self.risk_calculator.generate_compliance_report(regulations)
                    st.success("✅ Compliance analysis completed!")
                    
                    for reg, requirements in compliance_report.items():
                        with st.expander(f"📋 {reg} Requirements", expanded=True):
                            for req in requirements:
                                st.write(f"• {req}")
                except Exception as e:
                    st.error(f"⚠️ Error checking compliance: {str(e)}")
    
    def display_roi_analyzer(self):
        """ROI Analysis for AI Governance"""
        st.write("### 💰 ROI Analysis")
        
        with st.expander("ℹ️ About ROI Analysis", expanded=False):
            st.info("""
            **Calculate the financial impact of AI governance:**
            - Productivity savings from proper AI usage
            - Security incident cost reduction
            - Implementation costs
            - Return on investment and payback period
            """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            employees = st.number_input("Number of Employees", min_value=1, value=100,
                                      help="Total number of employees in your organization")
            avg_salary = st.number_input("Average Salary ($)", min_value=30000, value=60000,
                                       help="Average annual salary per employee")
            productivity_gain = st.slider("Expected Productivity Gain (%)", 0, 50, 15,
                                        help="Estimated productivity improvement from proper AI usage")
        
        with col2:
            security_incidents = st.number_input("Annual Security Incidents", min_value=0, value=2,
                                               help="Current number of security incidents per year")
            incident_cost = st.number_input("Cost per Incident ($)", min_value=1000, value=50000,
                                          help="Average cost to resolve a security incident")
            implementation_cost = st.number_input("Implementation Cost ($)", min_value=0, value=25000,
                                                help="Estimated cost to implement AI governance")
        
        if st.button("Calculate ROI", type="primary", use_container_width=True):
            with st.spinner("💰 Calculating financial impact..."):
                try:
                    roi_analysis = self.risk_calculator.calculate_roi(
                        employees, avg_salary, productivity_gain, security_incidents, incident_cost, implementation_cost
                    )
                    
                    st.success("✅ ROI analysis completed!")
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Annual Savings", f"${roi_analysis['annual_savings']:,.0f}")
                    with col2:
                        st.metric("ROI", f"{roi_analysis['roi_percentage']:.1f}%")
                    with col3:
                        st.metric("Payback Period", f"{roi_analysis['payback_months']} months")
                    
                    # Additional details
                    with st.expander("📊 Detailed Breakdown", expanded=False):
                        st.write(f"**Productivity Savings:** ${roi_analysis['productivity_savings']:,.0f}")
                        st.write(f"**Security Savings:** ${roi_analysis['security_savings']:,.0f}")
                        st.write(f"**Implementation Cost:** ${implementation_cost:,.0f}")
                        
                except Exception as e:
                    st.error(f"⚠️ Error calculating ROI: {str(e)}")
    
    def handle_voice_input(self):
        """Handle voice input through file upload"""
        return self.voice_handler.handle_audio_upload()
    
    def display_enhanced_analytics(self):
        """Display comprehensive analytics dashboard"""
        if not hasattr(st.session_state, 'show_analytics') or not st.session_state.show_analytics:
            return
        
        st.subheader("📊 Advanced Analytics Dashboard")
        
        # Conversation analytics
        analytics_data = self.analytics.get_comprehensive_analytics()
        
        if analytics_data:
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Interactions", analytics_data['total_interactions'])
            with col2:
                st.metric("Active Days", analytics_data['active_days'])
            with col3:
                st.metric("Avg. Engagement", f"{analytics_data['avg_engagement']:.1f}")
            with col4:
                st.metric("User Satisfaction", f"{analytics_data['satisfaction_score']:.1f}/5")
            
            # Charts
            col1, col2 = st.columns(2)
            
            with col1:
                st.plotly_chart(self.analytics.create_topic_analysis(), use_container_width=True)
            
            with col2:
                st.plotly_chart(self.analytics.create_engagement_timeline(), use_container_width=True)
            
            # Sentiment analysis
            st.plotly_chart(self.analytics.create_sentiment_analysis(), use_container_width=True)
        else:
            st.info("📈 Analytics data will appear here as you use the chatbot.")
    
    def export_comprehensive_report(self):
        """Generate and export comprehensive report"""
        if "messages" not in st.session_state or len(st.session_state.messages) == 0:
            st.warning("📝 No conversation data to export yet. Start chatting to generate a report!")
            return
        
        with st.spinner("📄 Generating comprehensive report..."):
            try:
                report = self.analytics.generate_comprehensive_report(st.session_state.messages)
                st.success("✅ Report generated successfully!")
                st.download_button(
                    "📥 Download Comprehensive Report",
                    report,
                    file_name=f"shadow_ai_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    use_container_width=True
                )
            except Exception as e:
                st.error(f"⚠️ Error generating report: {str(e)}")
    
    def run(self):
        st.markdown('<h1 class="main-header">🤖 Shadow AI Workplace Assistant</h1>', 
                   unsafe_allow_html=True)
        
        self.display_sidebar()
        
        # Initialize chat history
        if "messages" not in st.session_state:
            st.session_state.messages = [
                {
                    "role": "assistant",
                    "content": "Hello! I'm your enhanced Shadow AI assistant. I can help you understand risks, opportunities, and governance frameworks around unauthorized AI use in workplaces. I also offer risk assessment tools and analytics!"
                }
            ]
        
        # Show tutorial if requested or on first visit
        if hasattr(st.session_state, 'show_tutorial') and st.session_state.show_tutorial:
            self.show_welcome_tutorial()
            return
        
        # Main interface tabs
        tab1, tab2, tab3 = st.tabs(["💬 Chat", "🔧 Tools", "📈 Analytics"])
        
        with tab1:
            self.display_chat_interface()
        
        with tab2:
            self.display_interactive_tools()
        
        with tab3:
            self.display_enhanced_analytics()
    
    def display_chat_interface(self):
        """Display the main chat interface"""
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("💬 Chat Interface")
            
            # Display chat messages
            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.write(message["content"])
            
            # Handle auto-question from sample questions
            if hasattr(st.session_state, 'auto_question') and st.session_state.auto_question:
                user_input = st.session_state.auto_question
                del st.session_state.auto_question
                self.process_user_input(user_input)
            
            # Input method handling
            input_method = st.session_state.get("input_method", "Text")
            
            if input_method == "Voice Upload":
                voice_input = self.handle_voice_input()
                if voice_input:
                    self.process_user_input(voice_input)
                
                # Text fallback
                user_input = st.chat_input("Or type your message here...")
                if user_input:
                    self.process_user_input(user_input)
                    
            elif input_method == "File Analysis":
                self.handle_file_analysis()
                user_input = st.chat_input("Type your message here...")
                if user_input:
                    self.process_user_input(user_input)
                    
            else:
                user_input = st.chat_input("Type your message here...")
                if user_input:
                    self.process_user_input(user_input)
        
        with col2:
            self.display_insights_panel()
    
    def process_user_input(self, user_input):
        """Process user input and generate response"""
        # Sanitize input
        sanitized_input = self.security.sanitize_input(user_input)
        
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": sanitized_input})
        
        # Get bot response
        with st.chat_message("assistant"):
            with st.spinner("🤔 Analyzing your query..."):
                try:
                    response = self.chatbot.get_response(sanitized_input)
                    st.write(response)
                except Exception as e:
                    st.error("⚠️ I'm having trouble processing your request. Please try rephrasing your question.")
                    # Log the actual error for debugging
                    print(f"Chatbot error: {e}")
                    response = "I apologize, but I encountered an error processing your request. Please try asking in a different way."
                    st.write(response)
        
        st.session_state.messages.append({"role": "assistant", "content": response})
        
        # Save to database
        try:
            sentiment = self.chatbot.analyze_sentiment(sanitized_input)
            self.database.save_conversation(sanitized_input, response, 
                                          self.chatbot.classify_intent(sanitized_input), 
                                          sentiment)
        except Exception as e:
            print(f"Database save error: {e}")
        
        st.rerun()
    
    def handle_file_analysis(self):
        """Handle file upload for analysis"""
        st.subheader("📁 File Analysis")
        
        uploaded_file = st.file_uploader("Upload document for analysis", 
                                       type=['txt', 'pdf', 'docx'],
                                       help="Upload policies, reports, or documents for AI analysis")
        
        if uploaded_file is not None:
            # Validate file first
            is_valid, message = self.security.validate_file_upload(uploaded_file)
            
            if not is_valid:
                st.error(f"❌ {message}")
                return
                
            if st.button("Analyze Document", type="primary"):
                with st.spinner("🔍 Analyzing document content..."):
                    try:
                        analysis = self.chatbot.analyze_document(uploaded_file)
                        st.success("✅ Analysis completed!")
                        st.write("### Document Analysis Results")
                        st.write(analysis)
                    except Exception as e:
                        st.error(f"⚠️ Error analyzing document: {str(e)}")
    
    def display_insights_panel(self):
        """Display insights and quick facts panel"""
        st.subheader("📈 Shadow AI Insights")
        
        # Real-time statistics
        stats = self.chatbot.knowledge_base.get_statistics()
        
        for key, value in stats.items():
            with st.expander(f"📊 {key.replace('_', ' ').title()}"):
                st.write(value)
        
        # Quick facts carousel
        st.subheader("🔍 Did You Know?")
        facts = [
            "65% of employees use unauthorized AI tools without IT approval",
            "Companies with AI governance report 40% fewer security incidents",
            "Proper AI training can increase productivity by 23%",
            "78% of organizations lack clear AI usage policies",
            "Shadow AI costs businesses an average of $3.8M annually in security"
        ]
        
        fact_index = len(st.session_state.messages) % len(facts)
        st.info(f"💡 {facts[fact_index]}")
        
        # Risk indicator
        st.subheader("🎯 Risk Level")
        sample_risk = self.risk_calculator.calculate_sample_risk()
        risk_color = "high-risk" if sample_risk > 70 else "medium-risk" if sample_risk > 40 else "low-risk"
        risk_level = "High" if sample_risk > 70 else "Medium" if sample_risk > 40 else "Low"
        
        st.markdown(f'<div class="{risk_color}" style="text-align: center; font-size: 1.2em;">{risk_level} Risk Environment</div>', 
                   unsafe_allow_html=True)
        st.progress(sample_risk / 100)

if __name__ == "__main__":
    app = ShadowAIChatbotApp()
    app.run()