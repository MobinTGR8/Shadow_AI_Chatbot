import re
import random
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import pandas as pd
from knowledge_base import ShadowAIKnowledgeBase

class ShadowAIChatbot:
    def __init__(self):
        self.knowledge_base = ShadowAIKnowledgeBase()
        self.vectorizer = TfidfVectorizer()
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
        
        # Keyword-based classification
        risk_keywords = ['risk', 'danger', 'security', 'threat', 'compliance', 'legal']
        opportunity_keywords = ['benefit', 'opportunity', 'advantage', 'productivity', 'efficiency']
        governance_keywords = ['policy', 'governance', 'framework', 'regulation', 'control']
        
        if any(keyword in text_lower for keyword in risk_keywords):
            return 'risks'
        elif any(keyword in text_lower for keyword in opportunity_keywords):
            return 'opportunities'
        elif any(keyword in text_lower for keyword in governance_keywords):
            return 'governance'
        else:
            # Use ML similarity as fallback
            similarities = self.get_similarity_score(text)
            if len(similarities) > 0 and np.max(similarities) > 0.3:
                best_match_idx = np.argmax(similarities)
                return self.responses[best_match_idx]['category']
        
        return 'general'
    
    def generate_response(self, user_input, intent):
        """Generate response based on classified intent"""
        
        # Store conversation history
        self.conversation_history.append({
            'user_input': user_input,
            'intent': intent,
            'timestamp': pd.Timestamp.now()
        })
        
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
        
        # Fallback to general responses
        return self.knowledge_base.get_fallback_response()
    
    def get_response(self, user_input):
        """Main method to get chatbot response"""
        if not user_input.strip():
            return "Please provide a valid question about Shadow AI in workplaces."
        
        # Classify user intent
        intent = self.classify_intent(user_input)
        
        # Generate appropriate response
        response = self.generate_response(user_input, intent)
        
        return response
    
    def get_conversation_analytics(self):
        """Provide analytics on conversation patterns"""
        if not self.conversation_history:
            return None
        
        df = pd.DataFrame(self.conversation_history)
        
        analytics = {
            'total_interactions': len(df),
            'intent_distribution': df['intent'].value_counts().to_dict(),
            'recent_topics': df.tail(5)[['user_input', 'intent']].to_dict('records')
        }
        
        return analytics