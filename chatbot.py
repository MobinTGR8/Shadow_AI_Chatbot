import re
import random
import json
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from knowledge_base import ShadowAIKnowledgeBase
from transformers import pipeline
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from collections import Counter
import requests

class EnhancedShadowAIChatbot:
    def __init__(self):
        self.knowledge_base = ShadowAIKnowledgeBase()
        self.vectorizer = TfidfVectorizer()
        self.sentiment_analyzer = pipeline("sentiment-analysis")
        self.sia = SentimentIntensityAnalyzer()
        self.setup_model()
        self.conversation_history = []
        
    def setup_model(self):
        """Initialize the chatbot model with knowledge base"""
        # Prepare training data from knowledge base
        texts = []
        responses = []
        
        for category in ['risks', 'opportunities', 'governance']:
            for item in self.knowledge_base.data[category]:
                texts.append(item['question'])
                responses.append({
                    'response': item['answer'],
                    'category': category,
                    'confidence': 0.9
                })
        
        # Add general patterns
        general_patterns = self.knowledge_base.get_general_patterns()
        for pattern in general_patterns:
            texts.append(pattern['pattern'])
            responses.append({
                'response': pattern['response'],
                'category': 'general',
                'confidence': 0.8
            })
        
        self.texts = texts
        self.responses = responses
        
        if texts:
            self.tfidf_matrix = self.vectorizer.fit_transform(texts)
    
    def preprocess_text(self, text):
        """Clean and preprocess input text"""
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)
        return text
    
    def get_similarity_score(self, input_text):
        """Calculate similarity between input and knowledge base"""
        input_processed = self.preprocess_text(input_text)
        input_vector = self.vectorizer.transform([input_processed])
        
        similarities = cosine_similarity(input_vector, self.tfidf_matrix)
        return similarities[0]
    
    def classify_intent(self, text):
        """Classify user intent using keyword matching and ML"""
        text_lower = text.lower()
        
        # Enhanced keyword-based classification
        risk_keywords = ['risk', 'danger', 'security', 'threat', 'compliance', 'legal', 'breach', 'vulnerability']
        opportunity_keywords = ['benefit', 'opportunity', 'advantage', 'productivity', 'efficiency', 'improve', 'gain']
        governance_keywords = ['policy', 'governance', 'framework', 'regulation', 'control', 'management', 'oversight']
        
        risk_count = sum(1 for keyword in risk_keywords if keyword in text_lower)
        opportunity_count = sum(1 for keyword in opportunity_keywords if keyword in text_lower)
        governance_count = sum(1 for keyword in governance_keywords if keyword in text_lower)
        
        if risk_count > opportunity_count and risk_count > governance_count:
            return 'risks'
        elif opportunity_count > risk_count and opportunity_count > governance_count:
            return 'opportunities'
        elif governance_count > risk_count and governance_count > opportunity_count:
            return 'governance'
        else:
            # Use ML similarity as fallback
            similarities = self.get_similarity_score(text)
            if len(similarities) > 0 and np.max(similarities) > 0.3:
                best_match_idx = np.argmax(similarities)
                return self.responses[best_match_idx]['category']
        
        return 'general'
    
    def analyze_sentiment(self, text):
        """Analyze sentiment of user input"""
        try:
            result = self.sentiment_analyzer(text)[0]
            return result
        except:
            # Fallback to VADER
            scores = self.sia.polarity_scores(text)
            return {'label': 'POSITIVE' if scores['compound'] > 0 else 'NEGATIVE', 'score': abs(scores['compound'])}
    
    def get_context_aware_response(self, user_input):
        """Generate response considering conversation context"""
        if len(self.conversation_history) > 1:
            last_context = self.conversation_history[-2]['user_input']
            context_similarity = self.get_similarity_score(last_context + " " + user_input)
            
            if np.max(context_similarity) > 0.4:
                # Context is relevant, use it
                best_match_idx = np.argmax(context_similarity)
                return self.responses[best_match_idx]['response']
        
        return None
    
    def generate_response(self, user_input, intent):
        """Generate response based on classified intent"""
        
        # Store conversation history
        self.conversation_history.append({
            'user_input': user_input,
            'intent': intent,
            'timestamp': pd.Timestamp.now(),
            'sentiment': self.analyze_sentiment(user_input)
        })
        
        # Try context-aware response first
        context_response = self.get_context_aware_response(user_input)
        if context_response:
            return context_response
        
        # Get specific response based on intent
        if intent in ['risks', 'opportunities', 'governance']:
            response = self.knowledge_base.get_category_response(intent, user_input)
            if response:
                return response
        
        # Use similarity matching for general queries
        similarities = self.get_similarity_score(user_input)
        if len(similarities) > 0:
            best_match_idx = np.argmax(similarities)
            if similarities[best_match_idx] > 0.3:
                return self.responses[best_match_idx]['response']
        
        # Fallback to enhanced general responses
        return self.knowledge_base.get_enhanced_fallback_response(user_input)
    
    def get_response(self, user_input):
        """Main method to get chatbot response"""
        if not user_input.strip():
            return "Please provide a valid question about Shadow AI in workplaces."
        
        # Classify user intent
        intent = self.classify_intent(user_input)
        
        # Generate appropriate response
        response = self.generate_response(user_input, intent)
        
        return response
    
    def analyze_document(self, uploaded_file):
        """Analyze uploaded document for AI-related content"""
        # Simple text analysis - extend this for actual document processing
        content = uploaded_file.getvalue().decode('utf-8')[:1000]  # First 1000 chars
        
        analysis = f"""
        **Document Analysis Results:**
        
        - **Document Type**: {uploaded_file.type}
        - **Size**: {len(content)} characters
        - **Preliminary AI-related keywords found**: {self.extract_ai_keywords(content)}
        
        *For comprehensive analysis, consider integrating with document processing services.*
        """
        
        return analysis
    
    def extract_ai_keywords(self, text):
        """Extract AI-related keywords from text"""
        ai_keywords = ['ai', 'artificial intelligence', 'machine learning', 'chatgpt', 'llm', 
                      'algorithm', 'automation', 'neural network', 'deep learning']
        found_keywords = [keyword for keyword in ai_keywords if keyword in text.lower()]
        return found_keywords[:5]  # Return top 5
    
    def get_conversation_analytics(self):
        """Provide comprehensive analytics on conversation patterns"""
        if not self.conversation_history:
            return None
        
        df = pd.DataFrame(self.conversation_history)
        
        analytics = {
            'total_interactions': len(df),
            'intent_distribution': df['intent'].value_counts().to_dict(),
            'recent_topics': df.tail(5)[['user_input', 'intent']].to_dict('records'),
            'avg_sentiment_score': np.mean([conv['sentiment']['score'] for conv in self.conversation_history]),
            'active_hours': self.calculate_active_hours(df),
            'user_engagement_score': self.calculate_engagement_score()
        }
        
        return analytics
    
    def calculate_active_hours(self, df):
        """Calculate most active conversation hours"""
        if 'timestamp' in df.columns:
            df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
            return df['hour'].value_counts().head(3).to_dict()
        return {}
    
    def calculate_engagement_score(self):
        """Calculate user engagement score"""
        if len(self.conversation_history) < 2:
            return 0
        
        recent_conversations = self.conversation_history[-10:]  # Last 10 interactions
        engagement_indicators = [
            1 if len(conv['user_input']) > 20 else 0.5 for conv in recent_conversations
        ]
        return np.mean(engagement_indicators) * 10  # Scale to 0-10