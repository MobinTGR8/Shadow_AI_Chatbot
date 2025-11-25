import re
import json
from datetime import datetime
from utils.config import Config
from typing import List, Dict

class AIComplianceAnalyzer:
    """
    AI-powered compliance analysis engine.
    
    Analyzes organizational compliance against multiple regulatory frameworks
    including GDPR, HIPAA, CCPA, and SOX. Provides gap analysis and recommendations.
    """
    
    def __init__(self):
        self.regulation_knowledge_base = self._load_regulation_knowledge()
        self.compliance_patterns = self._load_compliance_patterns()
        self.base_score = Config.BASE_COMPLIANCE_SCORE
        self.depth_multipliers = Config.COMPLIANCE_DEPTH_MULTIPLIERS
    
    def analyze_compliance(self, regulations: List[str], scan_depth: str, 
                          organization_data: Dict) -> Dict:
        """AI-powered compliance analysis"""
        
        analysis_results = {
            'overall_score': 0,
            'critical_issues': 0,
            'action_items': 0,
            'regulation_analysis': {},
            'scan_timestamp': datetime.now().isoformat()
        }
        
        total_score = 0
        regulation_count = len(regulations)
        
        for regulation in regulations:
            reg_analysis = self._analyze_single_regulation(regulation, scan_depth, organization_data)
            analysis_results['regulation_analysis'][regulation] = reg_analysis
            total_score += reg_analysis['score']
            
            if reg_analysis['status'] == 'Non-Compliant':
                analysis_results['critical_issues'] += 1
            
            analysis_results['action_items'] += len(reg_analysis['findings'])
        
        if regulation_count > 0:
            analysis_results['overall_score'] = int(total_score / regulation_count)
        
        return analysis_results
    
    def _analyze_single_regulation(self, regulation, scan_depth, organization_data):
        """Analyze compliance for a single regulation"""
        
        # Get regulation knowledge
        reg_knowledge = self.regulation_knowledge_base.get(regulation, {})
        
        # Simulate AI analysis based on organization data and regulation requirements
        compliance_score = self._calculate_compliance_score(regulation, organization_data, scan_depth)
        
        analysis = {
            'regulation': regulation,
            'score': compliance_score,
            'status': self._get_compliance_status(compliance_score),
            'requirements': reg_knowledge.get('requirements', []),
            'findings': self._generate_findings(regulation, compliance_score, organization_data),
            'recommendations': self._generate_recommendations(regulation, compliance_score)
        }
        
        return analysis
    
    def _calculate_compliance_score(self, regulation: str, organization_data: Dict, 
                                     scan_depth: str) -> int:
        """AI calculation of compliance score"""
        base_score = self.base_score
        
        # Adjust based on organization factors
        industry = organization_data.get('industry', 'General')
        size = organization_data.get('size', 'Medium')
        
        # Industry adjustments
        industry_factors = {
            'Healthcare': {'HIPAA': 0.8, 'GDPR': 0.7, 'General': 0.6},
            'Finance': {'SOX': 0.9, 'GDPR': 0.7, 'PCI-DSS': 0.8, 'General': 0.5},
            'Technology': {'GDPR': 0.8, 'CCPA': 0.7, 'General': 0.7}
        }
        
        industry_factor = industry_factors.get(industry, {}).get(regulation, 0.6)
        
        # Size adjustments
        size_penalties = {
            'Small (<100)': -10,
            'Medium (100-1000)': 0,
            'Large (1000-5000)': -5,
            'Enterprise (>5000)': -15
        }
        
        size_penalty = size_penalties.get(size, 0)
        
        # Scan depth multiplier
        depth_multipliers = self.depth_multipliers
        
        depth_multiplier = depth_multipliers.get(scan_depth, 1.0)
        
        # Calculate final score
        final_score = (base_score * industry_factor + size_penalty) * depth_multiplier
        
        return max(0, min(100, int(final_score)))
    
    def _generate_findings(self, regulation, score, organization_data):
        """AI-generated compliance findings"""
        findings = []
        
        if score < 80:
            findings.append(f"{regulation} compliance framework needs strengthening")
        
        if score < 60:
            findings.append(f"Critical {regulation} requirements not fully implemented")
        
        if organization_data.get('industry') in ['Healthcare', 'Finance'] and score < 70:
            findings.append(f"Industry-specific {regulation} requirements need attention")
        
        # Add regulation-specific findings
        regulation_findings = {
            'GDPR': [
                "Data processing agreements with AI vendors required",
                "Right to explanation for AI decisions not implemented",
                "Data protection impact assessments needed for AI systems"
            ],
            'HIPAA': [
                "Business associate agreements missing for AI tools",
                "PHI encryption requirements not met for AI processing",
                "Audit trails incomplete for AI system access"
            ],
            'CCPA': [
                "Consumer opt-out mechanisms not implemented for AI data collection",
                "Data deletion requests not supported for AI training data",
                "Transparency requirements not met for AI decision making"
            ]
        }
        
        if score < 75 and regulation in regulation_findings:
            findings.extend(regulation_findings[regulation][:2])
        
        return findings
    
    def _generate_recommendations(self, regulation, score):
        """AI-generated compliance recommendations"""
        recommendations = []
        
        if score < 80:
            recommendations.append(f"Implement {regulation} compliance monitoring")
        
        if score < 70:
            recommendations.append(f"Conduct {regulation} gap analysis and remediation")
        
        if score < 60:
            recommendations.append(f"Engage {regulation} compliance experts for assessment")
        
        return recommendations
    
    def _get_compliance_status(self, score):
        """Determine compliance status based on score"""
        if score >= 90:
            return "Fully Compliant"
        elif score >= 75:
            return "Mostly Compliant"
        elif score >= 60:
            return "Partially Compliant"
        else:
            return "Non-Compliant"
    
    def _load_regulation_knowledge(self):
        """Load regulation knowledge base"""
        return {
            'GDPR': {
                'requirements': [
                    "Data protection by design and default",
                    "Lawful basis for processing",
                    "Data subject rights fulfillment",
                    "Data breach notification",
                    "Data protection impact assessments"
                ]
            },
            'HIPAA': {
                'requirements': [
                    "Administrative safeguards",
                    "Physical safeguards", 
                    "Technical safeguards",
                    "Organizational requirements",
                    "Policies and procedures"
                ]
            },
            'CCPA': {
                'requirements': [
                    "Right to know about personal information",
                    "Right to delete personal information",
                    "Right to opt-out of sale",
                    "Right to non-discrimination"
                ]
            }
        }
    
    def _load_compliance_patterns(self):
        """Load AI compliance patterns"""
        return {
            'common_gaps': [
                "Lack of AI-specific data processing agreements",
                "Insufficient transparency for AI decision-making",
                "Missing data protection impact assessments for AI",
                "Inadequate security controls for AI systems"
            ]
        }