import re
import random
import json
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from utils.knowledge_base import ShadowAIKnowledgeBase
from transformers import pipeline
from typing import Dict, List, Optional, Tuple
from functools import lru_cache
import streamlit as st

class EnhancedShadowAIChatbot:
    """
    Enhanced AI chatbot for Shadow AI guidance.
    
    Provides intelligent conversation about Shadow AI risks, opportunities,
    and governance frameworks. Uses TF-IDF vectorization and sentiment analysis.
    """
    
    def __init__(self):
        self.knowledge_base = ShadowAIKnowledgeBase()
        self.vectorizer = TfidfVectorizer(max_features=500, stop_words='english')
        
        # Use transformers for sentiment analysis with caching
        self.sentiment_analyzer = self._initialize_sentiment_analyzer()
        
        self.setup_model()
        self.conversation_history: List[Dict] = []
    
    def _initialize_sentiment_analyzer(self):
        """Initialize sentiment analyzer with fallback"""
        try:
            analyzer = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
            print("✅ Sentiment analyzer initialized successfully")
            return analyzer
        except Exception as e:
            print(f"⚠️ Could not initialize sentiment analyzer: {e}")
            return None
    
    def setup_model(self) -> None:
        """Initialize the chatbot model with knowledge base"""
        try:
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
                print("✅ Chatbot model trained successfully")
            else:
                print("⚠️ No training data available")
                
        except Exception as e:
            print(f"❌ Error setting up chatbot model: {e}")
    
    def preprocess_text(self, text: str) -> str:
        """Clean and preprocess input text"""
        try:
            text = text.lower()
            text = re.sub(r'[^\w\s]', '', text)
            return text
        except Exception as e:
            print(f"Error preprocessing text: {e}")
            return text.lower() if text else ""
    
    def get_similarity_score(self, input_text: str) -> np.ndarray:
        """Calculate similarity between input and knowledge base"""
        try:
            input_processed = self.preprocess_text(input_text)
            input_vector = self.vectorizer.transform([input_processed])
            
            similarities = cosine_similarity(input_vector, self.tfidf_matrix)
            return similarities[0]
        except Exception as e:
            print(f"Error calculating similarity: {e}")
            return np.array([])
    
    def classify_intent(self, text: str) -> str:
        """Classify user intent using keyword matching and ML"""
        try:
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
        except Exception as e:
            print(f"Error classifying intent: {e}")
            return 'general'
    
    def analyze_sentiment(self, text: str) -> Dict:
        """Analyze sentiment of user input"""
        try:
            if self.sentiment_analyzer:
                result = self.sentiment_analyzer(text)[0]
                return result
        except Exception as e:
            print(f"Error with sentiment analyzer: {e}")
        
        # Fallback: Simple rule-based sentiment analysis
        try:
            positive_words = ['good', 'great', 'excellent', 'amazing', 'wonderful', 'perfect', 'love', 'like', 'helpful', 'thanks', 'thank you']
            negative_words = ['bad', 'terrible', 'awful', 'horrible', 'hate', 'dislike', 'useless', 'poor', 'wrong', 'incorrect']
            
            text_lower = text.lower()
            positive_count = sum(1 for word in positive_words if word in text_lower)
            negative_count = sum(1 for word in negative_words if word in text_lower)
            
            if positive_count > negative_count:
                return {'label': 'POSITIVE', 'score': 0.8}
            elif negative_count > positive_count:
                return {'label': 'NEGATIVE', 'score': 0.8}
            else:
                return {'label': 'NEUTRAL', 'score': 0.5}
        except Exception as e:
            print(f"Error with fallback sentiment analysis: {e}")
            return {'label': 'NEUTRAL', 'score': 0.5}
    
    def get_context_aware_response(self, user_input: str) -> Optional[str]:
        """Generate response considering conversation context"""
        try:
            if len(self.conversation_history) > 1:
                last_context = self.conversation_history[-2]['user_input']
                context_similarity = self.get_similarity_score(last_context + " " + user_input)
                
                if np.max(context_similarity) > 0.4:
                    # Context is relevant, use it
                    best_match_idx = np.argmax(context_similarity)
                    return self.responses[best_match_idx]['response']
        except Exception as e:
            print(f"Error in context-aware response: {e}")
        
        return None
    
    def generate_response(self, user_input: str, intent: str) -> str:
        """Generate response based on classified intent"""
        try:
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
            
        except Exception as e:
            print(f"Error generating response: {e}")
            return "I apologize, but I'm having trouble processing your request right now. Please try rephrasing your question or ask about Shadow AI risks, opportunities, or governance frameworks."
    
    def get_response(self, user_input: str) -> str:
        """Main method to get chatbot response"""
        if not user_input or not user_input.strip():
            return "Please provide a valid question about Shadow AI in workplaces. I can help with risks, opportunities, and governance frameworks."
        
        try:
            # Classify user intent
            intent = self.classify_intent(user_input)
            
            # Generate appropriate response
            response = self.generate_response(user_input, intent)
            
            return response
            
        except Exception as e:
            print(f"Error in get_response: {e}")
            return "I'm experiencing technical difficulties. Please try again in a moment or rephrase your question about Shadow AI."
    
    def analyze_document(self, uploaded_file) -> str:
        """Analyze uploaded document for AI-related content"""
        try:
            content = uploaded_file.getvalue().decode('utf-8')[:1000]  # First 1000 chars
        except UnicodeDecodeError:
            try:
                content = str(uploaded_file.getvalue())[:1000]
            except Exception as e:
                return f"❌ Error reading file: {str(e)}"
        except Exception as e:
            return f"❌ Error reading file: {str(e)}"
        
        analysis = f"""
        **Document Analysis Results:**
        
        - **Document Type**: {uploaded_file.type}
        - **Size**: {len(content)} characters
        - **Preliminary AI-related keywords found**: {self.extract_ai_keywords(content)}
        
        *For comprehensive analysis, consider integrating with document processing services.*
        """
        
        return analysis
    
    def extract_ai_keywords(self, text: str) -> List[str]:
        """Extract AI-related keywords from text"""
        try:
            ai_keywords = ['ai', 'artificial intelligence', 'machine learning', 'chatgpt', 'llm', 
                          'algorithm', 'automation', 'neural network', 'deep learning']
            found_keywords = [keyword for keyword in ai_keywords if keyword in text.lower()]
            return found_keywords[:5]  # Return top 5
        except Exception as e:
            print(f"Error extracting keywords: {e}")
            return []
    
    def get_conversation_analytics(self) -> Optional[Dict]:
        """Provide comprehensive analytics on conversation patterns"""
        if not self.conversation_history:
            return None
        
        try:
            # Create DataFrame from conversation history
            data = []
            for conv in self.conversation_history:
                data.append({
                    'user_input': conv['user_input'],
                    'intent': conv['intent'],
                    'timestamp': conv['timestamp'],
                    'sentiment_score': conv['sentiment']['score'],
                    'sentiment_label': conv['sentiment']['label']
                })
            
            df = pd.DataFrame(data)
            
            analytics = {
                'total_interactions': len(df),
                'intent_distribution': df['intent'].value_counts().to_dict(),
                'recent_topics': df.tail(5)[['user_input', 'intent']].to_dict('records'),
                'avg_sentiment_score': df['sentiment_score'].mean(),
                'active_hours': self.calculate_active_hours(df),
                'user_engagement_score': self.calculate_engagement_score()
            }
            
            return analytics
        except Exception as e:
            print(f"Error generating analytics: {e}")
            return None
    
    def calculate_active_hours(self, df: pd.DataFrame) -> Dict:
        """Calculate most active conversation hours"""
        try:
            if 'timestamp' in df.columns:
                df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
                return df['hour'].value_counts().head(3).to_dict()
            return {}
        except Exception as e:
            print(f"Error calculating active hours: {e}")
            return {}
    
    def calculate_engagement_score(self) -> float:
        """Calculate user engagement score"""
        try:
            if len(self.conversation_history) < 2:
                return 0.0
            
            recent_conversations = self.conversation_history[-10:]  # Last 10 interactions
            engagement_indicators = [
                1.0 if len(conv['user_input']) > 20 else 0.5 for conv in recent_conversations
            ]
            return np.mean(engagement_indicators) * 10  # Scale to 0-10
        except Exception as e:
            print(f"Error calculating engagement score: {e}")
            return 0.0