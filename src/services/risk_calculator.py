import streamlit as st
import numpy as np
from datetime import datetime
from utils.config import Config
from typing import Tuple, List, Dict

class RiskCalculator:
    """Risk assessment calculator with configurable risk factors"""
    
    def __init__(self):
        self.risk_factors = self.initialize_risk_factors()
        self.base_risk_score = Config.BASE_RISK_SCORE
        self.high_risk_threshold = Config.HIGH_RISK_THRESHOLD
        self.medium_risk_threshold = Config.MEDIUM_RISK_THRESHOLD
    
    def initialize_risk_factors(self):
        """Initialize risk assessment factors"""
        return {
            'organization_size': {
                'Small (<100)': 0.8,
                'Medium (100-1000)': 1.0,
                'Large (1000-5000)': 1.3,
                'Enterprise (>5000)': 1.5
            },
            'industry_risk': {
                'Technology': 1.2,
                'Healthcare': 1.8,
                'Finance': 1.6,
                'Education': 1.1,
                'Government': 1.4,
                'Other': 1.0
            },
            'data_sensitivity': {
                'Low (Public)': 0.8,
                'Medium (Internal)': 1.0,
                'High (Confidential)': 1.5,
                'Critical (Regulated)': 2.0
            },
            'ai_usage_multiplier': 0.5  # Base + (usage_percentage * this)
        }
    
    def calculate_comprehensive_risk(self, org_size: str, industry: str, ai_usage: int, 
                                     data_sensitivity: str) -> Tuple[int, str, List[str]]:
        """Calculate comprehensive risk score"""
        base_score = self.base_risk_score
        
        # Calculate size factor
        size_factor = self.risk_factors['organization_size'].get(org_size, 1.0)
        
        # Calculate industry factor
        industry_factor = self.risk_factors['industry_risk'].get(industry, 1.0)
        
        # Calculate data sensitivity factor
        data_factor = self.risk_factors['data_sensitivity'].get(data_sensitivity, 1.0)
        
        # Calculate AI usage factor
        usage_factor = 1 + (ai_usage / 100) * self.risk_factors['ai_usage_multiplier']
        
        # Calculate final risk score
        risk_score = base_score * size_factor * industry_factor * data_factor * usage_factor
        risk_score = min(Config.RISK_SCORE_MAX, risk_score)  # Cap at max
        
        # Determine risk level
        if risk_score >= self.high_risk_threshold:
            risk_level = "High"
            recommendations = self.get_high_risk_recommendations()
        elif risk_score >= self.medium_risk_threshold:
            risk_level = "Medium"
            recommendations = self.get_medium_risk_recommendations()
        else:
            risk_level = "Low"
            recommendations = self.get_low_risk_recommendations()
        
        return int(risk_score), risk_level, recommendations
    
    def get_high_risk_recommendations(self):
        """Get recommendations for high-risk organizations"""
        return [
            "Implement immediate AI usage monitoring and controls",
            "Conduct comprehensive security audit of all AI tools",
            "Establish clear AI governance policies with executive oversight",
            "Provide mandatory AI security training for all employees",
            "Implement data loss prevention (DLP) solutions",
            "Create an AI tool approval process"
        ]
    
    def get_medium_risk_recommendations(self):
        """Get recommendations for medium-risk organizations"""
        return [
            "Develop and communicate AI usage guidelines",
            "Conduct risk assessment of current AI tools",
            "Provide AI security awareness training",
            "Establish monitoring for unauthorized AI usage",
            "Create an approved AI tools catalog",
            "Implement regular security reviews"
        ]
    
    def get_low_risk_recommendations(self):
        """Get recommendations for low-risk organizations"""
        return [
            "Maintain current AI governance practices",
            "Continue employee education on AI risks",
            "Monitor emerging AI threats and trends",
            "Establish baseline AI usage policies",
            "Conduct periodic risk assessments"
        ]
    
    def generate_policy_template(self, policy_type, company_name, industry):
        """Generate AI policy template"""
        templates = {
            "General AI Usage": f"""
AI USAGE POLICY - {company_name}

1. PURPOSE
This policy establishes guidelines for the appropriate use of Artificial Intelligence (AI) tools at {company_name}.

2. SCOPE
This policy applies to all employees, contractors, and stakeholders using AI technologies.

3. APPROVED AI TOOLS
- List organization-approved AI tools here
- Include usage guidelines for each tool

4. PROHIBITED ACTIVITIES
- Uploading confidential data to public AI tools
- Using unapproved AI applications
- Bypassing security controls

5. DATA PROTECTION
All AI usage must comply with data protection regulations and company security policies.

6. COMPLIANCE
Violations may result in disciplinary action up to and including termination.

Effective Date: {datetime.now().strftime('%Y-%m-%d')}
            """,
            
            "Data Security": f"""
AI DATA SECURITY POLICY - {company_name}

1. DATA CLASSIFICATION
- Public: Can be used with any AI tool
- Internal: Only with approved, secured AI tools
- Confidential: Requires specific approval
- Critical: Prohibited from AI tools

2. ENCRYPTION REQUIREMENTS
All data processed by AI tools must be encrypted in transit and at rest.

3. ACCESS CONTROLS
Implement role-based access controls for AI tool usage.

4. MONITORING
Continuous monitoring of AI tool usage and data access.

5. INCIDENT RESPONSE
Immediate reporting of any data breaches or security incidents.
            """
        }
        
        return templates.get(policy_type, "Policy template not available for selected type.")
    
    def generate_compliance_report(self, regulations):
        """Generate compliance requirements report"""
        compliance_requirements = {
            "GDPR": [
                "Data minimization - only necessary data for AI processing",
                "Right to explanation for automated decisions",
                "Data protection impact assessments",
                "Appropriate legal basis for processing",
                "Data subject rights fulfillment"
            ],
            "HIPAA": [
                "Business Associate Agreements with AI vendors",
                "Encryption of protected health information",
                "Access controls and audit trails",
                "Data breach notification procedures",
                "Minimum necessary data usage"
            ],
            "CCPA": [
                "Right to opt-out of AI data processing",
                "Transparency about data collection and use",
                "Data deletion rights for consumers",
                "Non-discrimination in AI algorithms",
                "Data security safeguards"
            ],
            "SOX": [
                "Internal controls over AI financial reporting",
                "Audit trails for AI-driven financial decisions",
                "Management assessment of AI controls",
                "Independent auditor review",
                "Documentation and testing of AI processes"
            ]
        }
        
        report = {}
        for regulation in regulations:
            report[regulation] = compliance_requirements.get(regulation, ["No specific requirements available."])
        
        return report
    
    def calculate_roi(self, employees, avg_salary, productivity_gain, security_incidents, incident_cost, implementation_cost):
        """Calculate ROI for AI governance implementation"""
        # Calculate productivity benefits
        annual_salary_cost = employees * avg_salary
        productivity_savings = annual_salary_cost * (productivity_gain / 100) * 0.3  # 30% realization
        
        # Calculate security incident savings
        incident_savings = security_incidents * incident_cost * 0.7  # 70% reduction
        
        # Total annual savings
        total_annual_savings = productivity_savings + incident_savings
        
        # ROI calculation
        if implementation_cost > 0:
            roi_percentage = ((total_annual_savings - implementation_cost) / implementation_cost) * 100
            payback_months = (implementation_cost / total_annual_savings) * 12 if total_annual_savings > 0 else 999
        else:
            roi_percentage = 0
            payback_months = 0
        
        return {
            'annual_savings': int(total_annual_savings),
            'roi_percentage': roi_percentage,
            'payback_months': int(payback_months),
            'productivity_savings': int(productivity_savings),
            'security_savings': int(incident_savings)
        }
    
    def calculate_sample_risk(self):
        """Calculate a sample risk score for demonstration"""
        return 65  # Sample medium-high risk