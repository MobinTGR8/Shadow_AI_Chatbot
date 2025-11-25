import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np
from collections import Counter

class AnalyticsDashboard:
    def __init__(self, chatbot):
        self.chatbot = chatbot
    
    def get_comprehensive_analytics(self):
        """Get comprehensive analytics data"""
        if not self.chatbot.conversation_history:
            return None
        
        df = pd.DataFrame(self.chatbot.conversation_history)
        
        # Calculate various metrics
        total_interactions = len(df)
        active_days = len(df['timestamp'].dt.date.unique()) if 'timestamp' in df.columns else 1
        avg_engagement = self.chatbot.calculate_engagement_score()
        
        # Sentiment analysis
        sentiment_scores = [conv['sentiment']['score'] for conv in self.chatbot.conversation_history]
        avg_sentiment = np.mean(sentiment_scores) if sentiment_scores else 0.5
        
        analytics = {
            'total_interactions': total_interactions,
            'active_days': active_days,
            'avg_engagement': avg_engagement,
            'satisfaction_score': (avg_sentiment * 2.5) + 2.5,  # Convert to 1-5 scale
            'intent_distribution': df['intent'].value_counts().to_dict(),
            'peak_hours': self.get_peak_hours(df),
            'common_topics': self.extract_common_topics(df)
        }
        
        return analytics
    
    def create_topic_analysis(self):
        """Create topic distribution chart"""
        analytics = self.get_comprehensive_analytics()
        if not analytics:
            return self.create_empty_chart("No data available")
        
        intents = analytics['intent_distribution']
        fig = px.pie(values=list(intents.values()), 
                    names=list(intents.keys()),
                    title='Conversation Topics Distribution',
                    color_discrete_sequence=px.colors.qualitative.Set3)
        fig.update_traces(textposition='inside', textinfo='percent+label')
        return fig
    
    def create_usage_timeline(self):
        """Create usage timeline chart"""
        return self.create_engagement_timeline()
    
    def create_sentiment_chart(self):
        """Create sentiment analysis chart"""
        return self.create_sentiment_analysis()
    
    def create_intent_analysis(self):
        """Create intent distribution chart (alias for topic analysis)"""
        return self.create_topic_analysis()
    
    def export_analytics_csv(self):
        """Export analytics data as CSV"""
        if not self.chatbot.conversation_history:
            return "timestamp,user_input,response,sentiment,intent\n"
        
        import io
        output = io.StringIO()
        output.write("timestamp,user_input,response,sentiment,intent\n")
        
        for conv in self.chatbot.conversation_history:
            timestamp = conv.get('timestamp', '')
            user_input = conv.get('user_input', '').replace(',', ';')
            response = conv.get('chatbot_response', '').replace(',', ';')
            sentiment = conv.get('sentiment', {}).get('label', 'NEUTRAL')
            intent = conv.get('intent', 'general')
            
            output.write(f"{timestamp},{user_input},{response},{sentiment},{intent}\n")
        
        return output.getvalue()
    
    def create_engagement_timeline(self):
        """Create engagement timeline chart"""
        if not self.chatbot.conversation_history:
            return self.create_empty_chart("No data available")
        
        df = pd.DataFrame(self.chatbot.conversation_history)
        
        if 'timestamp' not in df.columns:
            return self.create_empty_chart("No timestamp data")
        
        # Group by date
        df['date'] = pd.to_datetime(df['timestamp']).dt.date
        daily_counts = df.groupby('date').size().reset_index(name='count')
        
        fig = px.line(daily_counts, x='date', y='count',
                     title='Daily Conversation Activity',
                     labels={'date': 'Date', 'count': 'Number of Interactions'})
        fig.update_traces(line=dict(color='#1f77b4', width=3))
        
        return fig
    
    def create_sentiment_analysis(self):
        """Create sentiment analysis chart"""
        if not self.chatbot.conversation_history:
            return self.create_empty_chart("No data available")
        
        sentiments = [conv['sentiment'] for conv in self.chatbot.conversation_history]
        sentiment_counts = Counter([s['label'] for s in sentiments])
        
        fig = px.bar(x=list(sentiment_counts.keys()), y=list(sentiment_counts.values()),
                    title='User Sentiment Distribution',
                    labels={'x': 'Sentiment', 'y': 'Count'},
                    color=list(sentiment_counts.keys()),
                    color_discrete_map={'POSITIVE': '#2ecc71', 'NEGATIVE': '#e74c3c', 'NEUTRAL': '#f39c12'})
        
        return fig
    
    def get_peak_hours(self, df):
        """Get peak activity hours"""
        if 'timestamp' not in df.columns:
            return {}
        
        df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
        return df['hour'].value_counts().head(5).to_dict()
    
    def extract_common_topics(self, df):
        """Extract common topics from conversations"""
        all_text = ' '.join(df['user_input'].astype(str))
        words = all_text.lower().split()
        
        # Filter for meaningful words (extend this list)
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'}
        meaningful_words = [word for word in words if word not in stop_words and len(word) > 3]
        
        return Counter(meaningful_words).most_common(5)
    
    def create_empty_chart(self, message):
        """Create an empty chart with message"""
        fig = go.Figure()
        fig.add_annotation(text=message, xref="paper", yref="paper",
                          x=0.5, y=0.5, xanchor='center', yanchor='middle',
                          showarrow=False, font=dict(size=16))
        fig.update_layout(height=400)
        return fig
    
    def generate_comprehensive_report(self, messages):
        """Generate comprehensive analytics report"""
        analytics = self.get_comprehensive_analytics()
        
        report = f"""
        SHADOW AI CHATBOT ANALYTICS REPORT
        Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        {'='*50}
        
        SUMMARY STATISTICS:
        - Total Interactions: {analytics['total_interactions'] if analytics else 0}
        - Active Days: {analytics['active_days'] if analytics else 0}
        - Average Engagement Score: {analytics['avg_engagement'] if analytics else 0:.1f}/10
        - User Satisfaction: {analytics['satisfaction_score'] if analytics else 0:.1f}/5
        
        TOPIC DISTRIBUTION:
        {self.format_intent_distribution(analytics['intent_distribution'] if analytics else {})}
        
        RECENT CONVERSATIONS:
        {self.format_recent_conversations(messages[-5:] if messages else [])}
        
        RECOMMENDATIONS:
        1. Focus on high-engagement topics
        2. Address negative sentiment patterns
        3. Expand knowledge base based on common queries
        4. Implement user feedback mechanisms
        
        {'='*50}
        Report generated by Shadow AI Workplace Assistant
        """
        
        return report
    
    def format_intent_distribution(self, distribution):
        """Format intent distribution for report"""
        if not distribution:
            return "  No data available"
        
        formatted = ""
        for topic, count in distribution.items():
            percentage = (count / sum(distribution.values())) * 100
            formatted += f"  - {topic.title()}: {count} ({percentage:.1f}%)\n"
        return formatted
    
    def format_recent_conversations(self, messages):
        """Format recent conversations for report"""
        if not messages:
            return "  No recent conversations"
        
        formatted = ""
        for i, msg in enumerate(messages[-5:], 1):
            role = "User" if msg['role'] == 'user' else "Assistant"
            content = msg['content'][:100] + "..." if len(msg['content']) > 100 else msg['content']
            formatted += f"  {i}. {role}: {content}\n"
        return formatted