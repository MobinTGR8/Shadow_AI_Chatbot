import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
import joblib
import random
from datetime import datetime
from utils.config import Config
from typing import Dict, List

class AIRiskPredictor:
    """AI Risk Prediction Engine with configurable thresholds"""
    
    def __init__(self):
        self.model = self._initialize_model()
        self.scaler = StandardScaler()
        self.risk_patterns = self._load_risk_patterns()
        self.base_risk_score = Config.BASE_RISK_SCORE
        
    def _initialize_model(self):
        """Initialize or load pre-trained risk prediction model"""
        try:
            # In production, this would load a pre-trained model
            # For demo, we'll use a simulated model
            return RandomForestRegressor(n_estimators=100, random_state=42)
        except:
            return None
    
    def _load_risk_patterns(self):
        """Load known risk patterns and correlations"""
        return {
            'high_risk_combinations': [
                {'ai_tools': 'high', 'data_sensitivity': 'high', 'controls': 'low'},
                {'adoption': 'high', 'compliance': 'critical', 'training': 'low'}
            ],
            'industry_risk_factors': {
                'Healthcare': {'hipaa_risk': 0.8, 'data_breach_cost': 5000000},
                'Finance': {'sox_risk': 0.7, 'compliance_cost': 3000000},
                'Technology': {'ip_risk': 0.6, 'competitive_risk': 0.7}
            }
        }
    
    def predict_risk(self, risk_params: Dict) -> Dict:
        """Predict organizational risk using AI model"""
        
        # Feature engineering
        features = self._engineer_features(risk_params)
        
        # Simulate AI model prediction (replace with actual model in production)
        overall_risk_score = self._simulate_risk_prediction(features)
        
        # Generate comprehensive risk analysis
        risk_analysis = {
            'overall_risk': {
                'score': overall_risk_score,
                'level': self._get_risk_level(overall_risk_score)
            },
            'security_risk': self._calculate_security_risk(features),
            'compliance_risk': self._calculate_compliance_risk(features),
            'financial_impact': self._predict_financial_impact(features),
            'pattern_analysis': self._analyze_risk_patterns(features),
            'key_risk_factors': self._identify_key_factors(features),
            'confidence': random.randint(85, 96),
            'recommendations': self._generate_ai_recommendations(features)
        }
        
        return risk_analysis
    
    def _engineer_features(self, params: Dict) -> Dict:
        """Engineer features for AI model"""
        return {
            'ai_tool_density': params['ai_tool_count'] / 50,  # Normalized
            'adoption_rate': params['employee_ai_adoption'] / 100,
            'data_sensitivity_score': params['data_sensitivity'] / 10,
            'security_maturity': params['security_controls'] / 10,
            'compliance_weight': self._map_compliance_weight(params['compliance_requirements']),
            'industry_factor': self._get_industry_factor(),
            'organization_size_factor': self._get_size_factor()
        }
    
    def _simulate_risk_prediction(self, features: Dict) -> float:
        """Simulate AI model prediction (replace with actual model)"""
        base_risk = (
            features['ai_tool_density'] * 0.3 +
            features['adoption_rate'] * 0.2 +
            features['data_sensitivity_score'] * 0.25 +
            (1 - features['security_maturity']) * 0.15 +
            features['compliance_weight'] * 0.1
        ) * 100
        
        # Add some randomness and industry factors
        industry_impact = features['industry_factor'] * 10
        size_impact = features['organization_size_factor'] * 5
        
        return min(Config.RISK_SCORE_MAX, max(Config.RISK_SCORE_MIN, 
                   base_risk + industry_impact + size_impact + random.uniform(-5, 5)))
    
    def _calculate_security_risk(self, features):
        """Calculate security-specific risk"""
        security_risk = (
            features['data_sensitivity_score'] * 0.4 +
            (1 - features['security_maturity']) * 0.4 +
            features['ai_tool_density'] * 0.2
        ) * 100
        return int(security_risk)
    
    def _calculate_compliance_risk(self, features):
        """Calculate compliance-specific risk"""
        compliance_risk = (
            features['compliance_weight'] * 0.6 +
            features['ai_tool_density'] * 0.2 +
            features['adoption_rate'] * 0.2
        ) * 100
        return int(compliance_risk)
    
    def _predict_financial_impact(self, features):
        """Predict potential financial impact"""
        base_impact = (
            features['data_sensitivity_score'] * 5000000 +
            features['compliance_weight'] * 2000000 +
            features['ai_tool_density'] * 1000000
        )
        return int(base_impact * (1 + random.uniform(-0.2, 0.2)))
    
    def _analyze_risk_patterns(self, features):
        """AI analysis of risk patterns"""
        patterns = []
        
        if features['ai_tool_density'] > 0.6 and features['security_maturity'] < 0.5:
            patterns.append("High AI tool usage with low security maturity detected")
        
        if features['data_sensitivity_score'] > 0.7 and features['adoption_rate'] > 0.8:
            patterns.append("Sensitive data with high AI adoption creates significant exposure")
        
        if features['compliance_weight'] > 0.8 and features['ai_tool_density'] > 0.5:
            patterns.append("Stringent compliance requirements with extensive AI usage")
        
        return " | ".join(patterns) if patterns else "Standard risk profile detected"
    
    def _identify_key_factors(self, features):
        """Identify key risk factors"""
        factors = []
        
        factor_scores = {
            'Data Sensitivity': features['data_sensitivity_score'],
            'AI Tool Proliferation': features['ai_tool_density'],
            'Employee Adoption Rate': features['adoption_rate'],
            'Security Control Gaps': 1 - features['security_maturity'],
            'Compliance Requirements': features['compliance_weight']
        }
        
        # Get top 3 factors
        top_factors = sorted(factor_scores.items(), key=lambda x: x[1], reverse=True)[:3]
        
        for factor, score in top_factors:
            if score > 0.6:
                factors.append(f"{factor} (High Impact)")
            elif score > 0.3:
                factors.append(f"{factor} (Medium Impact)")
        
        return factors
    
    def _generate_ai_recommendations(self, features):
        """AI-generated risk mitigation recommendations"""
        recommendations = []
        
        # Security recommendations
        if features['security_maturity'] < 0.6:
            recommendations.append({
                'action': 'Implement AI-specific security controls',
                'impact': 'High',
                'priority': 'Critical',
                'timeline': '30 days'
            })
        
        # Compliance recommendations
        if features['compliance_weight'] > 0.7:
            recommendations.append({
                'action': 'Conduct comprehensive AI compliance audit',
                'impact': 'High',
                'priority': 'Critical',
                'timeline': '60 days'
            })
        
        # Data protection recommendations
        if features['data_sensitivity_score'] > 0.7:
            recommendations.append({
                'action': 'Deploy data loss prevention for AI tools',
                'impact': 'High',
                'priority': 'High',
                'timeline': '45 days'
            })
        
        # General recommendations
        recommendations.extend([
            {
                'action': 'Establish AI governance committee',
                'impact': 'Medium',
                'priority': 'High',
                'timeline': '90 days'
            },
            {
                'action': 'Implement AI usage monitoring',
                'impact': 'Medium',
                'priority': 'Medium',
                'timeline': '60 days'
            }
        ])
        
        return recommendations
    
    def _map_compliance_weight(self, compliance_level):
        """Map compliance level to numerical weight"""
        weights = {'Low': 0.3, 'Medium': 0.6, 'High': 0.8, 'Critical': 0.95}
        return weights.get(compliance_level, 0.6)
    
    def _get_industry_factor(self):
        """Get industry-specific risk factor"""
        # Simplified - in production, this would be more sophisticated
        return random.uniform(0.1, 0.3)
    
    def _get_size_factor(self):
        """Get organization size factor"""
        # Simplified - in production, this would be more sophisticated
        return random.uniform(0.05, 0.15)
    
    def _get_risk_level(self, score):
        """Convert risk score to level"""
        if score >= 70:
            return "High"
        elif score >= 40:
            return "Medium"
        else:
            return "Low"