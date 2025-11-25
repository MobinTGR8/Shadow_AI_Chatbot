import re
import hashlib
import secrets
import os
from datetime import datetime, timedelta
from typing import Tuple, Dict
from utils.config import Config

class SecurityManager:
    def __init__(self):
        self.allowed_domains = Config.ALLOWED_DOMAINS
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
        # Simple in-memory rate limiting - in production use Redis
        self.rate_limit_store: Dict[str, list] = {}
    
    def sanitize_input(self, user_input: str) -> str:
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
    
    def hash_sensitive_data(self, data: str) -> str:
        """Hash sensitive data with salt for added security"""
        try:
            # Generate a random salt
            salt = secrets.token_bytes(Config.SALT_LENGTH)
            # Hash the data with salt
            hash_obj = hashlib.pbkdf2_hmac(
                Config.HASH_ALGORITHM,
                data.encode(),
                salt,
                100000  # iterations
            )
            # Return salt + hash as hex
            return salt.hex() + hash_obj.hex()
        except Exception as e:
            print(f"Error hashing data: {e}")
            return hashlib.sha256(data.encode()).hexdigest()
    
    def audit_log(self, action: str, user_id: str = "anonymous", details: str = "") -> Dict:
        """Create security audit log entry"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'action': action,
            'user_id': user_id,
            'details': details,
            'ip_address': '127.0.0.1'  # In real implementation, get from request
        }
        
        try:
            # In production, this would write to a secure log file or database
            log_file = f"{Config.LOG_DIR}/security_audit.log"
            with open(log_file, 'a') as f:
                f.write(f"{log_entry}\n")
        except Exception as e:
            print(f"Error writing to audit log: {e}")
        
        return log_entry
    
    def check_rate_limit(self, user_identifier: str, action: str, limit: int = 10, 
                        window_minutes: int = 1) -> Tuple[bool, int, int]:
        """Rate limiting implementation"""
        try:
            current_time = datetime.now()
            cutoff_time = current_time - timedelta(minutes=window_minutes)
            
            key = f"{user_identifier}:{action}"
            
            # Initialize if not present
            if key not in self.rate_limit_store:
                self.rate_limit_store[key] = []
            
            # Remove old requests outside the window
            self.rate_limit_store[key] = [
                req_time for req_time in self.rate_limit_store[key]
                if req_time > cutoff_time
            ]
            
            request_count = len(self.rate_limit_store[key])
            
            if request_count >= limit:
                return False, limit, request_count
            
            # Add current request
            self.rate_limit_store[key].append(current_time)
            
            return True, limit, request_count + 1
        except Exception as e:
            print(f"Error checking rate limit: {e}")
            return True, limit, 0
    
    def validate_api_key(self, api_key):
        """Validate API key (placeholder for real implementation)"""
        # In production, validate against database or key management service
        return api_key.startswith('sk_') and len(api_key) > 20