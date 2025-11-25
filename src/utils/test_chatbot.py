import unittest
from src.models.chatbot import EnhancedShadowAIChatbot

class TestShadowAIChatbot(unittest.TestCase):
    def setUp(self):
        self.chatbot = EnhancedShadowAIChatbot()
    
    def test_initialization(self):
        self.assertIsNotNone(self.chatbot.knowledge_base)
        self.assertIsNotNone(self.chatbot.vectorizer)
    
    def test_response_generation(self):
        test_cases = [
            "What are the risks of shadow AI?",
            "Tell me about AI opportunities",
            "How to govern shadow AI?",
            "What is shadow AI?"
        ]
        
        for question in test_cases:
            response = self.chatbot.get_response(question)
            self.assertIsInstance(response, str)
            self.assertGreater(len(response), 0)
    
    def test_intent_classification(self):
        test_cases = [
            ("security risks", "risks"),
            ("productivity benefits", "opportunities"),
            ("governance framework", "governance")
        ]
        
        for question, expected_intent in test_cases:
            intent = self.chatbot.classify_intent(question)
            self.assertEqual(intent, expected_intent)

if __name__ == '__main__':
    unittest.main()