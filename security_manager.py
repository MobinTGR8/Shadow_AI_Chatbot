import re
import hashlib
import secrets
from datetime import datetime

class SecurityManager:
    def __init__(self):
        self.allowed_domains = ['company.com', 'organization.org']
        self.suspicious_patterns = [
            r'<script.*?>.*?</script>',
            r'javascript:',
            r'on\w+\s*=',
            r'<iframe.*?>.*?</iframe>',
            r'SELECT.*FROM',
            r'INSERT.*INTO',
            r'DROP.*TABLE',
            r'UNION.*SELECT'
        ]
    
    def sanitize_input(self, user_input):
        """Sanitize user input to prevent XSS and injection attacks"""
        if not user_input:
            return user_input
        
        # Remove suspicious patterns
        sanitized = user_input
        for pattern in self.suspicious_patterns:
            sanitized = re.sub(pattern, '', sanitized, flags=re.IGNORECASE)
        
        # Escape HTML characters
        sanitized = (sanitized.replace('&', '&amp;')
                    .replace('<', '&lt;')
                    .replace('>', '&gt;')
                    .replace('"', '&quot;')
                    .replace("'", '&#x27;'))
        
        return sanitized
    
    def validate_file_upload(self, uploaded_file):
        """Validate uploaded files for security"""
        allowed_audio_types = ['audio/wav', 'audio/mpeg', 'audio/mp4', 'audio/ogg']
        allowed_document_types = ['text/plain', 'application/pdf', 
                                 'application/vnd.openxmlformats-officedocument.wordprocessingml.document']
        
        max_file_size = 10 * 1024 * 1024  # 10MB
        
        # Check file type
        if uploaded_file.type not in allowed_audio_types + allowed_document_types:
            return False, f"File type {uploaded_file.type} not allowed"
        
        # Check file size
        if uploaded_file.size > max_file_size:
            return False, f"File size {uploaded_file.size} exceeds maximum allowed size {max_file_size}"
        
        # Check file name for potential threats
        if not self.is_safe_filename(uploaded_file.name):
            return False, "File name contains potentially dangerous characters"
        
        return True, "File validated successfully"
    
    def is_safe_filename(self, filename):
        """Check if filename is safe"""
        dangerous_patterns = [r'\.\./', r'/', r'\\', r':', r'%00']
        for pattern in dangerous_patterns:
            if re.search(pattern, filename):
                return False
        return True
    
    def generate_session_token(self):
        """Generate secure session token"""
        return secrets.token_urlsafe(32)
    
    def hash_sensitive_data(self, data):
        """Hash sensitive data"""
        return hashlib.sha256(data.encode()).hexdigest()
    
    def audit_log(self, action, user_id="anonymous", details=""):
        """Create security audit log entry"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'action': action,
            'user_id': user_id,
            'details': details,
            'ip_address': '127.0.0.1'  # In real implementation, get from request
        }
        
        # In production, this would write to a secure log file or database
        print(f"SECURITY AUDIT: {log_entry}")
        
        return log_entry
    
    def check_rate_limit(self, user_identifier, action, limit=10, window_minutes=1):
        """Simple rate limiting implementation"""
        # In production, this would use Redis or similar for distributed rate limiting
        # This is a simplified version for demonstration
        current_time = datetime.now()
        
        # Mock implementation - in real scenario, track requests in database
        # For now, always return True (no rate limiting)
        return True, limit, 0
    
    def validate_api_key(self, api_key):
        """Validate API key (placeholder for real implementation)"""
        # In production, validate against database or key management service
        return api_key.startswith('sk_') and len(api_key) > 20