import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from utils.config import Config
from typing import Dict, List

class ShadowAIDetector:
    """AI-powered shadow AI detection system with configurable thresholds"""
    
    def __init__(self):
        self.ai_tool_signatures = self._load_ai_tool_signatures()
        self.behavior_patterns = self._load_behavior_patterns()
        self.detection_threshold = Config.DETECTION_THRESHOLD
        self.network_weights = Config.NETWORK_ANALYSIS_WEIGHTS
        self.behavior_weights = Config.BEHAVIOR_ANALYSIS_WEIGHTS
        self.org_risk_weight = Config.ORG_RISK_WEIGHT
    
    def detect_shadow_ai(self, network_data, user_behavior, organization_data):
        """AI-powered shadow AI detection"""
        
        # Analyze multiple detection methods
        network_confidence = self._analyze_network_patterns(network_data)
        behavior_confidence = self._analyze_user_behavior(user_behavior)
        organizational_risk = self._assess_organizational_risk(organization_data)
        
        # Combine confidence scores
        overall_confidence = (
            network_confidence * 0.4 +
            behavior_confidence * 0.4 +
            organizational_risk * 0.2
        )
        
        # Generate detection results
        detection_results = {
            'confidence': int(overall_confidence * 100),
            'tools_detected': self._identify_suspected_tools(network_data),
            'risk_level': self._determine_risk_level(overall_confidence),
            'analysis': self._generate_detection_analysis(network_data, user_behavior),
            'recommendations': self._generate_detection_recommendations(overall_confidence),
            'detection_timestamp': datetime.now().isoformat()
        }
        
        return detection_results
    
    def _analyze_network_patterns(self, network_data):
        """Analyze network traffic for AI tool signatures"""
        confidence_score = 0.0
        
        # Analyze suspicious domains
        suspicious_domains = network_data.get('suspicious_domains', 0)
        if suspicious_domains > 10:
            confidence_score += 0.3
        elif suspicious_domains > 5:
            confidence_score += 0.15
        
        # Analyze encrypted flows
        encrypted_flows = network_data.get('encrypted_flows', 0)
        if encrypted_flows > 200:
            confidence_score += 0.3
        elif encrypted_flows > 100:
            confidence_score += 0.15
        
        # Analyze unauthorized uploads
        unauthorized_uploads = network_data.get('unauthorized_uploads', 0)
        if unauthorized_uploads > 30:
            confidence_score += 0.4
        elif unauthorized_uploads > 15:
            confidence_score += 0.2
        
        return min(1.0, confidence_score)
    
    def _analyze_user_behavior(self, user_behavior):
        """Analyze user behavior patterns"""
        confidence_score = 0.0
        
        # Unusual activity patterns
        unusual_activity = user_behavior.get('unusual_activity', 0)
        if unusual_activity > 20:
            confidence_score += 0.3
        elif unusual_activity > 10:
            confidence_score += 0.15
        
        # Policy violations
        policy_violations = user_behavior.get('policy_violations', 0)
        if policy_violations > 15:
            confidence_score += 0.3
        elif policy_violations > 8:
            confidence_score += 0.15
        
        # Access anomalies
        access_anomalies = user_behavior.get('access_anomalies', 0)
        if access_anomalies > 5:
            confidence_score += 0.4
        elif access_anomalies > 2:
            confidence_score += 0.2
        
        return min(1.0, confidence_score)
    
    def _assess_organizational_risk(self, organization_data):
        """Assess organizational risk factors"""
        risk_score = 0.0
        
        # Size-based risk
        size = organization_data.get('size', 'Medium')
        size_risks = {
            'Small (<100)': 0.3,
            'Medium (100-1000)': 0.5,
            'Large (1000-5000)': 0.7,
            'Enterprise (>5000)': 0.8
        }
        risk_score += size_risks.get(size, 0.5)
        
        # Industry-based risk
        industry = organization_data.get('industry', 'Technology')
        industry_risks = {
            'Technology': 0.8,
            'Healthcare': 0.7,
            'Finance': 0.9,
            'Education': 0.6,
            'Government': 0.5
        }
        risk_score += industry_risks.get(industry, 0.6) * 0.5
        
        return min(1.0, risk_score / 1.5)
    
    def _identify_suspected_tools(self, network_data):
        """Identify suspected AI tools based on patterns"""
        base_tools = 0
        
        # Estimate based on network activity
        suspicious_domains = network_data.get('suspicious_domains', 0)
        base_tools += max(0, suspicious_domains // 3)
        
        encrypted_flows = network_data.get('encrypted_flows', 0)
        base_tools += max(0, encrypted_flows // 50)
        
        return min(20, base_tools)  # Cap at reasonable number
    
    def _determine_risk_level(self, confidence):
        """Determine risk level based on detection confidence"""
        if confidence >= 0.8:
            return "High"
        elif confidence >= 0.6:
            return "Medium"
        else:
            return "Low"
    
    def _generate_detection_analysis(self, network_data, user_behavior):
        """Generate AI analysis of detection results"""
        analysis_parts = []
        
        if network_data.get('suspicious_domains', 0) > 10:
            analysis_parts.append("Multiple AI-related domain patterns detected")
        
        if network_data.get('encrypted_flows', 0) > 200:
            analysis_parts.append("High volume of encrypted AI data transfers")
        
        if user_behavior.get('unusual_activity', 0) > 20:
            analysis_parts.append("Significant unusual user behavior patterns")
        
        if user_behavior.get('policy_violations', 0) > 15:
            analysis_parts.append("Multiple policy violation signals detected")
        
        return " | ".join(analysis_parts) if analysis_parts else "Standard monitoring patterns"
    
    def _generate_detection_recommendations(self, confidence):
        """Generate AI recommendations based on detection confidence"""
        recommendations = []
        
        if confidence >= 0.8:
            recommendations.extend([
                "Immediate investigation of detected shadow AI usage",
                "Implement network-level AI tool blocking",
                "Conduct employee awareness training",
                "Deploy advanced behavioral analytics"
            ])
        elif confidence >= 0.6:
            recommendations.extend([
                "Enhanced monitoring of suspected AI tools",
                "Review and update AI usage policies",
                "Conduct targeted employee education",
                "Implement AI tool approval process"
            ])
        else:
            recommendations.extend([
                "Continue routine monitoring",
                "Maintain current AI governance policies",
                "Periodic review of AI tool landscape"
            ])
        
        return recommendations
    
    def _load_ai_tool_signatures(self):
        """Load known AI tool network signatures"""
        return {
            'chatgpt': ['openai.com', 'chat.openai.com', 'api.openai.com'],
            'bard': ['bard.google.com', 'generativeai.google.com'],
            'claude': ['claude.ai', 'anthropic.com'],
            'midjourney': ['midjourney.com', 'cdn.midjourney.com'],
            'stability_ai': ['stability.ai', 'api.stability.ai']
        }
    
    def _load_behavior_patterns(self):
        """Load known shadow AI behavior patterns"""
        return {
            'high_risk_behaviors': [
                "Frequent large data uploads to unknown domains",
                "Access to AI tools during non-working hours",
                "Multiple failed authentication attempts to AI platforms",
                "Unusual data access patterns before AI tool usage"
            ],
            'suspicious_sequences': [
                "Data download → AI tool access → Data upload",
                "Multiple quick sessions to different AI tools",
                "Access from unauthorized devices or locations"
            ]
        }