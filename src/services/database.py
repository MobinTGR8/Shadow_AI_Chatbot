import sqlite3
import pandas as pd
from datetime import datetime
import json

class ConversationDatabase:
    def __init__(self):
        self.conn = sqlite3.connect('chatbot_conversations.db', check_same_thread=False)
        self.create_tables()
    
    def create_tables(self):
        """Create necessary database tables"""
        # Conversations table
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_input TEXT,
                bot_response TEXT,
                intent TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                sentiment_score REAL,
                sentiment_label TEXT,
                session_id TEXT
            )
        ''')
        
        # Analytics table
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS analytics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                metric_name TEXT,
                metric_value REAL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # User feedback table
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id INTEGER,
                rating INTEGER,
                comments TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (conversation_id) REFERENCES conversations (id)
            )
        ''')
        
        self.conn.commit()
    
    def save_conversation(self, user_input, bot_response, intent, sentiment, session_id="default"):
        """Save conversation to database"""
        try:
            self.conn.execute('''
                INSERT INTO conversations (user_input, bot_response, intent, sentiment_score, sentiment_label, session_id)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (user_input, bot_response, intent, sentiment.get('score', 0.5), sentiment.get('label', 'NEUTRAL'), session_id))
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error saving conversation: {e}")
            return False
    
    def get_conversation_history(self, limit=100, session_id="default"):
        """Retrieve conversation history"""
        try:
            df = pd.read_sql_query('''
                SELECT * FROM conversations 
                WHERE session_id = ? 
                ORDER BY timestamp DESC 
                LIMIT ?
            ''', self.conn, params=(session_id, limit))
            return df
        except Exception as e:
            print(f"Error retrieving conversation history: {e}")
            return pd.DataFrame()
    
    def get_analytics_data(self, days=30):
        """Get analytics data for specified period"""
        try:
            query = '''
                SELECT 
                    DATE(timestamp) as date,
                    COUNT(*) as conversation_count,
                    AVG(sentiment_score) as avg_sentiment,
                    COUNT(DISTINCT intent) as unique_intents
                FROM conversations 
                WHERE timestamp >= DATE('now', ?)
                GROUP BY DATE(timestamp)
                ORDER BY date
            '''
            df = pd.read_sql_query(query, self.conn, params=(f'-{days} days',))
            return df
        except Exception as e:
            print(f"Error retrieving analytics data: {e}")
            return pd.DataFrame()
    
    def save_feedback(self, conversation_id, rating, comments=""):
        """Save user feedback"""
        try:
            self.conn.execute('''
                INSERT INTO feedback (conversation_id, rating, comments)
                VALUES (?, ?, ?)
            ''', (conversation_id, rating, comments))
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error saving feedback: {e}")
            return False
    
    def get_feedback_stats(self):
        """Get feedback statistics"""
        try:
            df = pd.read_sql_query('''
                SELECT 
                    AVG(rating) as avg_rating,
                    COUNT(*) as total_feedback,
                    COUNT(CASE WHEN rating >= 4 THEN 1 END) as positive_feedback
                FROM feedback
            ''', self.conn)
            return df.iloc[0].to_dict() if not df.empty else {}
        except Exception as e:
            print(f"Error retrieving feedback stats: {e}")
            return {}
    
    def close_connection(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()