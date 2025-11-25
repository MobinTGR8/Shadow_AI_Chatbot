"""
Centralized logging module for Shadow AI Platform
Provides structured logging with different log levels and outputs
"""

import logging
import sys
from datetime import datetime
from typing import Optional

class PlatformLogger:
    """Centralized logging for the entire platform"""
    
    _instance = None
    _loggers = {}
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        self.log_dir = "logs"
        self._setup_logging()
        self._initialized = True
    
    def _setup_logging(self):
        """Setup logging configuration"""
        try:
            import os
            if not os.path.exists(self.log_dir):
                os.makedirs(self.log_dir)
        except Exception as e:
            print(f"Warning: Could not create log directory: {e}")
    
    def get_logger(self, name: str) -> logging.Logger:
        """Get or create a logger for a specific module"""
        if name not in self._loggers:
            logger = logging.getLogger(name)
            logger.setLevel(logging.DEBUG)
            
            # Console handler
            console_handler = logging.StreamHandler(sys.stdout)
            console_handler.setLevel(logging.INFO)
            console_formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                datefmt='%Y-%m-%d %H:%M:%S'
            )
            console_handler.setFormatter(console_formatter)
            logger.addHandler(console_handler)
            
            # File handler
            try:
                file_handler = logging.FileHandler(
                    f"{self.log_dir}/{name}_{datetime.now().strftime('%Y%m%d')}.log"
                )
                file_handler.setLevel(logging.DEBUG)
                file_formatter = logging.Formatter(
                    '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    datefmt='%Y-%m-%d %H:%M:%S'
                )
                file_handler.setFormatter(file_formatter)
                logger.addHandler(file_handler)
            except Exception as e:
                print(f"Warning: Could not setup file logging: {e}")
            
            self._loggers[name] = logger
        
        return self._loggers[name]
    
    @staticmethod
    def log_exception(logger: logging.Logger, exception: Exception, context: str = ""):
        """Log exception with context"""
        logger.exception(f"Exception occurred {f'in {context}' if context else ''}: {str(exception)}")
    
    @staticmethod
    def log_security_event(logger: logging.Logger, action: str, user_id: str = "anonymous", 
                          details: str = "", severity: str = "INFO"):
        """Log security-related events"""
        level = getattr(logging, severity, logging.INFO)
        logger.log(level, f"SECURITY_EVENT: action={action}, user={user_id}, details={details}")

# Global logger instance
_logger_instance = PlatformLogger()

def get_logger(name: str) -> logging.Logger:
    """Convenience function to get a logger"""
    return _logger_instance.get_logger(name)
