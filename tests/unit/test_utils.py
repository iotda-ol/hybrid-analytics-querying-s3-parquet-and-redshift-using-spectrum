"""
Unit Tests for Utilities
"""

import pytest
import logging
from src.utils.logger import setup_logger
from src.utils.config_loader import ConfigLoader
from src.utils.retry_decorator import retry_on_failure


class TestLogger:
    """Test logging setup"""
    
    def test_setup_logger(self):
        """Test logger creation"""
        logger = setup_logger('test_logger', level='INFO')
        
        assert logger is not None
        assert logger.name == 'test_logger'
        assert logger.level == logging.INFO
        
    def test_logger_levels(self):
        """Test different log levels"""
        debug_logger = setup_logger('debug', level='DEBUG')
        info_logger = setup_logger('info', level='INFO')
        
        assert debug_logger.level == logging.DEBUG
        assert info_logger.level == logging.INFO


class TestConfigLoader:
    """Test configuration loader"""
    
    def test_config_loader_initialization(self):
        """Test ConfigLoader can be initialized"""
        config = ConfigLoader()
        assert config is not None
        
    def test_get_with_default(self):
        """Test getting value with default"""
        config = ConfigLoader()
        value = config.get('NONEXISTENT_KEY', 'default_value')
        assert value == 'default_value'
        
    def test_get_int(self):
        """Test getting integer value"""
        config = ConfigLoader()
        value = config.get_int('NONEXISTENT_KEY', 42)
        assert value == 42
        assert isinstance(value, int)
        
    def test_get_bool(self):
        """Test getting boolean value"""
        config = ConfigLoader()
        value = config.get_bool('NONEXISTENT_KEY', True)
        assert value is True
        assert isinstance(value, bool)


class TestRetryDecorator:
    """Test retry decorator"""
    
    def test_successful_call(self):
        """Test function that succeeds on first try"""
        call_count = 0
        
        @retry_on_failure(max_attempts=3)
        def successful_function():
            nonlocal call_count
            call_count += 1
            return "success"
        
        result = successful_function()
        assert result == "success"
        assert call_count == 1
        
    def test_retry_on_failure(self):
        """Test function that fails then succeeds"""
        call_count = 0
        
        @retry_on_failure(max_attempts=3, delay=0.1)
        def flaky_function():
            nonlocal call_count
            call_count += 1
            if call_count < 2:
                raise ValueError("Temporary error")
            return "success"
        
        result = flaky_function()
        assert result == "success"
        assert call_count == 2
        
    def test_max_attempts_exceeded(self):
        """Test function that fails all attempts"""
        call_count = 0
        
        @retry_on_failure(max_attempts=3, delay=0.1)
        def always_fails():
            nonlocal call_count
            call_count += 1
            raise ValueError("Permanent error")
        
        with pytest.raises(ValueError):
            always_fails()
        
        assert call_count == 3
