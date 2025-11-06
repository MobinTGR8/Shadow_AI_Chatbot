import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from chatbot import ShadowAIChatbot
from voice_handler import VoiceHandler
import base64
from datetime import datetime
import json

class ShadowAIChatbotApp:
    def __init__(self):
        self.chatbot = ShadowAIChatbot()
        self.voice_handler = VoiceHandler()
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
        }
        .sub-header {
            font-size: 1.5rem;
            color: #2e86ab;
            margin-bottom: 1rem;
        }
        .chat-message {
            padding: 1rem;
            border-radius: 0.5rem;
            margin-bottom: 1rem;
        }
        .user-message {
            background-color: #e3f2fd;
            border-left: 4px solid #2196f3;
        }
        .bot-message {
            background-color: #f3e5f5;
            border-left: 4px solid #9c27b0;
        }
        </style>
        """, unsafe_allow_html=True)
    
    def display_sidebar(self):
        with st.sidebar:
            st.title("🔮 Shadow AI Chatbot")
            st.markdown("---")
            
            st.subheader("About Shadow AI")
            st.info("""
            Shadow AI refers to unauthorized AI tools used by employees 
            without organizational approval. This chatbot explores:
            - **Risks**: Security, compliance, data privacy
            - **Opportunities**: Productivity, innovation
            - **Governance**: Frameworks and best practices
            """)
            
            st.subheader("Chat Options")
            input_method = st.radio(
                "Choose input method:",
                ["Text", "Voice"]
            )
            
            st.subheader("Quick Actions")
            if st.button("Clear Conversation"):
                st.session_state.messages = []
                st.rerun()
                
            if st.button("Export Conversation"):
                self.export_conversation()
    
    def export_conversation(self):
        if "messages" in st.session_state:
            conversation = "\n".join([
                f"{msg['role']}: {msg['content']}" 
                for msg in st.session_state.messages
            ])
            st.download_button(
                "Download Conversation",
                conversation,
                f"shadow_ai_conversation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            )
    
    def handle_voice_input(self):
        st.subheader("🎤 Voice Input")
        col1, col2 = st.columns([3, 1])
        
        with col1:
            audio_data = self.voice_handler.record_audio()
            
        with col2:
            if st.button("Record", key="record_voice"):
                if audio_data:
                    text_input = self.voice_handler.speech_to_text(audio_data)
                    if text_input:
                        return text_input
        return None
    
    def display_statistics(self):
        if "messages" in st.session_state and len(st.session_state.messages) > 0:
            st.subheader("📊 Conversation Statistics")
            
            # Count message types
            user_msgs = [msg for msg in st.session_state.messages if msg["role"] == "user"]
            bot_msgs = [msg for msg in st.session_state.messages if msg["role"] == "assistant"]
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Total Messages", len(st.session_state.messages))
            with col2:
                st.metric("Your Messages", len(user_msgs))
            with col3:
                st.metric("Bot Responses", len(bot_msgs))
    
    def run(self):
        st.markdown('<h1 class="main-header">🤖 Shadow AI Workplace Assistant</h1>', 
                   unsafe_allow_html=True)
        
        self.display_sidebar()
        
        # Initialize chat history
        if "messages" not in st.session_state:
            st.session_state.messages = [
                {
                    "role": "assistant",
                    "content": "Hello! I'm your Shadow AI assistant. I can help you understand the risks, opportunities, and governance frameworks around unauthorized AI use in workplaces. How can I assist you today?"
                }
            ]
        
        # Main chat interface
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("💬 Chat Interface")
            
            # Display chat messages
            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.write(message["content"])
            
            # Input method
            input_method = st.session_state.get("input_method", "Text")
            
            if input_method == "Voice":
                voice_input = self.handle_voice_input()
                if voice_input:
                    user_input = voice_input
                else:
                    user_input = st.chat_input("Or type your message here...")
            else:
                user_input = st.chat_input("Type your message here...")
            
            # Process user input
            if user_input:
                # Add user message to chat history
                st.session_state.messages.append({"role": "user", "content": user_input})
                with st.chat_message("user"):
                    st.write(user_input)
                
                # Get bot response
                with st.chat_message("assistant"):
                    with st.spinner("Analyzing your query..."):
                        response = self.chatbot.get_response(user_input)
                        st.write(response)
                
                st.session_state.messages.append({"role": "assistant", "content": response})
                
                # Rerun to update the chat
                st.rerun()
        
        with col2:
            st.subheader("📈 Shadow AI Insights")
            
            # Display key statistics
            stats_data = {
                "Aspect": ["Security Incidents", "Productivity Gain", 
                          "Compliance Issues", "Cost Savings"],
                "Impact Score": [75, 60, 80, 45]
            }
            
            df = pd.DataFrame(stats_data)
            fig, ax = plt.subplots(figsize=(8, 6))
            sns.barplot(data=df, x="Impact Score", y="Aspect", palette="viridis")
            ax.set_title("Shadow AI Impact Analysis")
            st.pyplot(fig)
            
            # Quick facts
            st.subheader("🔍 Quick Facts")
            facts = [
                "65% of employees use unauthorized AI tools",
                "Average productivity gain: 23%",
                "Data breach risk increases by 40%",
                "78% of organizations lack clear AI policies"
            ]
            
            for fact in facts:
                st.write(f"• {fact}")
        
        # Display statistics
        self.display_statistics()

if __name__ == "__main__":
    app = ShadowAIChatbotApp()
    app.run()