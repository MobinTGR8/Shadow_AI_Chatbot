import random
from datetime import datetime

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

⚖️ **Compliance Violations**: Potential breaches of GDPR, HIPAA, or other regulatory frameworks.

🔍 **Lack of Audit Trails**: No proper logging or monitoring of AI tool usage.

📝 **Intellectual Property Risks**: Company secrets might be exposed to third-party AI models.'''
                },
                {
                    'question': 'compliance risks with unauthorized ai',
                    'answer': '''**Compliance Risks:**

📝 **Regulatory Violations**: Using AI tools that don\'t comply with industry regulations like GDPR, CCPA, or SOX.

🔍 **Audit Failures**: Shadow AI usage can lead to failed compliance audits and legal penalties.

📋 **Documentation Gaps**: Lack of proper documentation for AI decision-making processes.

💼 **Legal Liability**: Organizations may face lawsuits from improper AI use.

🌐 **Cross-Border Issues**: Data transfer across borders without proper legal frameworks.

⚖️ **Ethical Compliance**: Potential violations of ethical AI guidelines and principles.

📊 **Reporting Requirements**: Failure to meet regulatory reporting for AI systems.'''
                },
                {
                    'question': 'financial risks costs',
                    'answer': '''**Financial Risks and Costs:**

💰 **Direct Financial Loss**: Data breaches can cost millions in fines and remediation.

📈 **Productivity Loss**: Time wasted on inefficient or inappropriate AI tools.

🔧 **IT Support Costs**: Increased burden on IT teams managing unauthorized tools.

⚖️ **Legal and Compliance Costs**: Fines, legal fees, and compliance remediation.

🛡️ **Security Investment**: Additional security measures needed to mitigate risks.

📉 **Reputation Damage**: Loss of customer trust and business opportunities.

🔄 **Integration Costs**: Cost of later integrating or replacing shadow AI tools.'''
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

🎯 **Employee Empowerment**: Gives employees tools to solve problems creatively.

💰 **Cost Savings**: Reduced need for expensive enterprise software licenses.

📊 **Data Insights**: Quick analysis and insights from business data.

🌱 **Skill Development**: Employees learn valuable AI skills organically.'''
                },
                {
                    'question': 'how can shadow ai improve efficiency',
                    'answer': '''**Efficiency Improvements:**

⏱️ **Time Savings**: AI can reduce time spent on routine tasks by 40-60%.

📊 **Data Analysis**: Quick insights from large datasets without formal IT requests.

🤖 **Automation**: Automating repetitive tasks like data entry, reporting, and analysis.

🔍 **Enhanced Decision Making**: AI-powered analytics for better business decisions.

💬 **Improved Communication**: AI assistants for better internal and external communication.

📝 **Content Creation**: Faster drafting of documents, emails, and reports.

🔧 **Problem Solving**: AI-assisted troubleshooting and solution finding.

📈 **Performance Monitoring**: Real-time analytics and performance tracking.'''
                },
                {
                    'question': 'innovation opportunities',
                    'answer': '''**Innovation Opportunities:**

🔬 **R&D Acceleration**: Faster research and development with AI assistance.

🎨 **Creative Solutions**: New approaches to old problems through AI thinking.

🔄 **Process Reinvention**: Complete reimagining of business processes.

📱 **New Product Development**: AI-powered features and services.

🤝 **Enhanced Collaboration**: Better team collaboration through AI tools.

🌐 **Market Insights**: Deeper understanding of customer needs and trends.

🚀 **Rapid Prototyping**: Quick testing of ideas and concepts.

📊 **Predictive Analytics**: Anticipating market changes and opportunities.'''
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

⚖️ **Compliance Checklists**: Ensure AI tools meet legal and regulatory requirements.

🔍 **Audit Procedures**: Regular audits of AI tool usage and compliance.

🛡️ **Security Controls**: Technical controls to prevent unauthorized AI usage.'''
                },
                {
                    'question': 'how to manage shadow ai in organizations',
                    'answer': '''**Management Strategies:**

1. **Awareness Campaigns**: Educate employees about risks and approved alternatives.

2. **Official AI Catalog**: Provide curated list of approved AI tools.

3. **Sandbox Environment**: Allow safe experimentation with new AI technologies.

4. **Regular Audits**: Monitor and audit AI tool usage across the organization.

5. **Feedback Mechanisms**: Create channels for employees to suggest new AI tools.

6. **Risk-Based Approach**: Focus on high-risk applications while allowing low-risk innovation.

7. **Training Programs**: Regular AI literacy and security training.

8. **Leadership Support**: Executive sponsorship for AI governance initiatives.'''
                },
                {
                    'question': 'best practices policies',
                    'answer': '''**Best Practices and Policies:**

📝 **Clear Usage Guidelines**: Document what is and isn't allowed with AI tools.

🛡️ **Data Classification**: Define what data can be used with different AI tools.

🔐 **Security Standards**: Minimum security requirements for AI applications.

📊 **Monitoring and Reporting**: Regular reports on AI tool usage and impacts.

🎓 **Training Requirements**: Mandatory AI training for relevant staff.

⚖️ **Compliance Alignment**: Ensure AI usage aligns with industry regulations.

🔄 **Continuous Improvement**: Regular review and update of AI policies.

🤝 **Stakeholder Engagement**: Involve all relevant departments in AI governance.'''
                }
            ]
        }
        
        self.general_patterns = [
            {
                'pattern': 'hello hi hey',
                'response': 'Hello! I\'m your Shadow AI assistant. I can help you understand risks, opportunities, and governance around unauthorized AI use in workplaces. How can I assist you today?'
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
• May also drive innovation and productivity

**Current Trends:**
- 65% of employees use unauthorized AI tools
- Average organization has 5-10 different shadow AI tools in use
- Security incidents increased by 40% due to shadow AI'''
            },
            {
                'pattern': 'thank you thanks',
                'response': 'You\'re welcome! Feel free to ask more about Shadow AI risks, opportunities, or governance frameworks. Is there anything specific you\'d like to know more about?'
            },
            {
                'pattern': 'help support',
                'response': '''I can help you with:

🔍 **Understanding Shadow AI**: Risks, benefits, and management
📊 **Risk Assessment**: Evaluate your organization\'s exposure
🛡️ **Security Guidance**: Best practices for AI security
⚖️ **Compliance Help**: Regulatory requirements and frameworks
📈 **Opportunity Analysis**: How to leverage AI safely
🔧 **Tool Recommendations**: Approved AI tools and alternatives

What would you like to explore?'''
            }
        ]
    
    def get_category_response(self, category, user_input):
        """Get response for specific category"""
        user_input_lower = user_input.lower()
        for item in self.data[category]:
            # Check if any keyword from the question is in user input
            keywords = item['question'].split()
            if any(keyword in user_input_lower for keyword in keywords):
                return item['answer']
        return None
    
    def get_general_patterns(self):
        return self.general_patterns
    
    def get_enhanced_fallback_response(self, user_input):
        """Return enhanced fallback response with context"""
        user_input_lower = user_input.lower()
        
        # Check for specific topics in user input
        if any(word in user_input_lower for word in ['chatgpt', 'openai', 'bard', 'copilot']):
            return self.get_tool_specific_response(user_input)
        
        if any(word in user_input_lower for word in ['cost', 'price', 'financial', 'money']):
            return '''**Financial Aspects of Shadow AI:**

💰 **Cost Considerations:**
- Direct costs: Subscription fees for unauthorized tools
- Indirect costs: Security breaches, compliance fines
- Opportunity costs: Wasted time on ineffective tools
- Mitigation costs: Additional security measures needed

💡 **Cost-Saving Opportunities:**
- Consolidated enterprise licenses
- Reduced manual work through automation
- Faster problem resolution
- Improved decision making

Would you like more specific financial analysis or risk assessment?'''
        
        # Enhanced fallback responses
        enhanced_fallback_responses = [
            f"I understand you're asking about '{user_input}'. Shadow AI is a complex topic. Could you specify if you're interested in:\n\n• Security risks and compliance issues\n• Productivity benefits and opportunities\n• Governance frameworks and best practices\n• Specific AI tools or use cases",
            f"That's an interesting question about Shadow AI. Based on your query '{user_input}', I recommend exploring:\n\n🔒 **Security Perspective**: Data protection and compliance risks\n🚀 **Opportunity Perspective**: Productivity gains and innovation\n🛡️ **Governance Perspective**: Policies and management strategies\n\nWhich aspect would you like to focus on?",
            f"Shadow AI encompasses many dimensions. Your question '{user_input}' could relate to:\n\n• **Risk Management**: Identifying and mitigating AI-related risks\n• **Value Creation**: Leveraging AI for business benefits\n• **Compliance**: Meeting regulatory requirements\n• **Implementation**: Practical steps for AI governance\n\nWhich area interests you most?",
            f"I specialize in Shadow AI topics. Your query '{user_input}' might be addressed through:\n\n📋 Risk assessment frameworks\n💡 Opportunity identification methods\n⚖️ Compliance requirement checklists\n🔧 Tool evaluation criteria\n\nWould you like me to elaborate on any of these approaches?"
        ]
        
        return random.choice(enhanced_fallback_responses)
    
    def get_tool_specific_response(self, user_input):
        """Get response for specific AI tools"""
        user_input_lower = user_input.lower()
        
        if 'chatgpt' in user_input_lower or 'openai' in user_input_lower:
            return '''**ChatGPT/OpenAI Specific Guidance:**

🛡️ **Security Considerations:**
- Data sent to ChatGPT may be used for training
- No enterprise-grade data protection by default
- Potential exposure of confidential information
- Lack of audit trails and access controls

✅ **Safe Usage Practices:**
- Use ChatGPT Enterprise for business data
- Avoid sharing sensitive or proprietary information
- Implement data loss prevention tools
- Establish clear usage guidelines

🔧 **Alternatives:**
- Microsoft Copilot (with commercial data protection)
- Self-hosted open-source models
- Enterprise AI platforms with data governance'''
        
        return "I can provide specific guidance on various AI tools. Could you specify which tool you're concerned about?"
    
    def get_statistics(self):
        """Provide relevant statistics about Shadow AI"""
        stats = {
            'employee_usage': '''**Employee Usage Statistics:**
- 65% of employees use unauthorized AI tools at work
- Average of 8 different AI tools per employee
- 45% use AI for content creation and writing
- 30% use AI for data analysis and reporting
- 25% use AI for coding and development tasks''',
            
            'productivity_impact': '''**Productivity Impact:**
- Average productivity increase: 23%
- Time savings on routine tasks: 40-60%
- 72% of users report improved work quality
- 55% say AI helps with creative tasks
- Average ROI on AI tools: 3.5x''',
            
            'security_incidents': '''**Security Incidents:**
- 40% increase in security incidents related to shadow AI
- Average cost of AI-related data breach: $3.8M
- 78% of organizations experienced AI-related security issues
- Only 35% have incident response plans for AI breaches
- 62% of breaches involved unauthorized data sharing''',
            
            'governance_gaps': '''**Governance Gaps:**
- 78% of organizations lack clear AI usage policies
- Only 45% provide AI security training
- 67% don't monitor AI tool usage
- 52% have no AI tool approval process
- 83% plan to implement AI governance in next 12 months'''
        }
        return stats
    
    def get_latest_news(self):
        """Get latest Shadow AI news and trends"""
        return {
            'trends': [
                "Rising adoption of generative AI in enterprises",
                "Increased regulatory focus on AI governance",
                "Growing market for AI security solutions",
                "Shift from prohibition to managed adoption"
            ],
            'regulations': [
                "EU AI Act implementation timeline",
                "US Executive Order on AI safety",
                "Global standards for AI accountability",
                "Industry-specific AI compliance requirements"
            ]
        }