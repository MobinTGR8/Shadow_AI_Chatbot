class ShadowAIKnowledgeBase:
    def __init__(self):
        self.data = {
            'risks': [
                {
                    'question': 'what are the security risks of shadow ai',
                    'answer': '''**Security Risks of Shadow AI:**

🔒 **Data Breaches**: Unauthorized AI tools may not comply with security protocols, leading to potential data leaks.

🛡️ **Lack of Encryption**: Shadow AI applications often lack proper encryption for sensitive data.

🔓 **Vulnerability Exploitation**: Unvetted tools can have security vulnerabilities that attackers can exploit.

📊 **Data Sovereignty Issues**: Data might be stored in unauthorized locations or jurisdictions.

⚖️ **Compliance Violations**: Potential breaches of GDPR, HIPAA, or other regulatory frameworks.'''
                },
                {
                    'question': 'compliance risks with unauthorized ai',
                    'answer': '''**Compliance Risks:**

📝 **Regulatory Violations**: Using AI tools that don\'t comply with industry regulations like GDPR, CCPA, or SOX.

🔍 **Audit Failures**: Shadow AI usage can lead to failed compliance audits and legal penalties.

📋 **Documentation Gaps**: Lack of proper documentation for AI decision-making processes.

💼 **Legal Liability**: Organizations may face lawsuits from improper AI use.

🌐 **Cross-Border Issues**: Data transfer across borders without proper legal frameworks.'''
                }
            ],
            'opportunities': [
                {
                    'question': 'what are the benefits of shadow ai',
                    'answer': '''**Opportunities and Benefits:**

🚀 **Increased Productivity**: Employees can complete tasks faster using AI tools.

💡 **Innovation Culture**: Encourages experimentation and technological adoption.

🔄 **Process Optimization**: AI can automate repetitive tasks and streamline workflows.

📈 **Competitive Advantage**: Early adoption of AI technologies can provide edge.

🎯 **Employee Empowerment**: Gives employees tools to solve problems creatively.'''
                },
                {
                    'question': 'how can shadow ai improve efficiency',
                    'answer': '''**Efficiency Improvements:**

⏱️ **Time Savings**: AI can reduce time spent on routine tasks by 40-60%.

📊 **Data Analysis**: Quick insights from large datasets without formal IT requests.

🤖 **Automation**: Automating repetitive tasks like data entry, reporting, and analysis.

🔍 **Enhanced Decision Making**: AI-powered analytics for better business decisions.

💬 **Improved Communication**: AI assistants for better internal and external communication.'''
                }
            ],
            'governance': [
                {
                    'question': 'what governance frameworks for shadow ai',
                    'answer': '''**Governance Frameworks:**

🏛️ **AI Policy Development**: Create comprehensive AI usage policies and guidelines.

🔐 **Risk Assessment Framework**: Regular assessment of AI tools and their impacts.

📚 **Employee Training**: Educate staff on approved AI tools and proper usage.

✅ **Approval Processes**: Establish clear processes for AI tool vetting and approval.

📊 **Monitoring Systems**: Implement tools to detect and monitor shadow AI usage.

⚖️ **Compliance Checklists**: Ensure AI tools meet legal and regulatory requirements.'''
                },
                {
                    'question': 'how to manage shadow ai in organizations',
                    'answer': '''**Management Strategies:**

1. **Awareness Campaigns**: Educate employees about risks and approved alternatives.

2. **Official AI Catalog**: Provide curated list of approved AI tools.

3. **Sandbox Environment**: Allow safe experimentation with new AI technologies.

4. **Regular Audits**: Monitor and audit AI tool usage across the organization.

5. **Feedback Mechanisms**: Create channels for employees to suggest new AI tools.

6. **Risk-Based Approach**: Focus on high-risk applications while allowing low-risk innovation.'''
                }
            ]
        }
        
        self.general_patterns = [
            {
                'pattern': 'hello hi hey',
                'response': 'Hello! I\'m your Shadow AI assistant. I can help you understand risks, opportunities, and governance around unauthorized AI use in workplaces.'
            },
            {
                'pattern': 'what is shadow ai',
                'response': '''**Shadow AI** refers to artificial intelligence tools and applications that employees use without official organizational approval or oversight. 

It\'s similar to "Shadow IT" but specifically focused on AI technologies like:
- ChatGPT and other LLMs
- AI-powered productivity tools
- Machine learning applications
- Automated data analysis tools

Key characteristics:
• Used without IT department approval
• Often cloud-based and easily accessible
• Can pose security and compliance risks
• May also drive innovation and productivity'''
            },
            {
                'pattern': 'thank you thanks',
                'response': 'You\'re welcome! Feel free to ask more about Shadow AI risks, opportunities, or governance frameworks.'
            }
        ]
    
    def get_category_response(self, category, user_input):
        """Get response for specific category"""
        for item in self.data[category]:
            if any(keyword in user_input.lower() for keyword in item['question'].split()):
                return item['answer']
        return None
    
    def get_general_patterns(self):
        return self.general_patterns
    
    def get_fallback_response(self):
        """Return response when no specific match is found"""
        fallback_responses = [
            "I understand you're asking about Shadow AI. Could you be more specific about whether you're interested in risks, opportunities, or governance aspects?",
            "That's an interesting question about Shadow AI. Would you like to know more about the security risks, productivity benefits, or how to properly govern these tools?",
            "I specialize in Shadow AI topics. You might want to ask about:\n• Security and compliance risks\n• Productivity opportunities\n• Governance frameworks\n• Management strategies",
            "Shadow AI is a complex topic. Could you clarify if you're concerned about risks, interested in benefits, or looking for governance guidance?"
        ]
        
        import random
        return random.choice(fallback_responses)
    
    def get_statistics(self):
        """Provide relevant statistics about Shadow AI"""
        stats = {
            'employee_usage': '65% of employees use unauthorized AI tools at work',
            'productivity_gain': 'Average productivity increase: 23%',
            'security_incidents': '40% increase in security incidents related to shadow AI',
            'policy_gap': '78% of organizations lack clear AI usage policies',
            'cost_savings': 'Potential cost savings: 15-30% through proper AI governance'
        }
        return stats