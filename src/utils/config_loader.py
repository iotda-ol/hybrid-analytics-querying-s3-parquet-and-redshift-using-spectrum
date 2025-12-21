"""
Configuration Loader
Load and manage application configuration from environment variables and files
"""

import os
from pathlib import Path
from typing import Any, Optional
from dotenv import load_dotenv
import yaml


class ConfigLoader:
    """Load configuration from environment variables and YAML files"""
    
    def __init__(self, env_file: Optional[str] = None):
        """
        Initialize configuration loader
        
        Args:
            env_file: Path to .env file (optional)
        """
        if env_file:
            load_dotenv(env_file)
        else:
            # Try to load from default locations
            env = os.getenv('ENVIRONMENT', 'dev')
            env_path = Path(f"config/environments/.env.{env}")
            if env_path.exists():
                load_dotenv(env_path)
                
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value
        
        Args:
            key: Configuration key
            default: Default value if key not found
            
        Returns:
            Configuration value
        """
        return os.getenv(key, default)
        
    def get_int(self, key: str, default: int = 0) -> int:
        """Get integer configuration value"""
        value = self.get(key, str(default))
        return int(value)
        
    def get_bool(self, key: str, default: bool = False) -> bool:
        """Get boolean configuration value"""
        value = self.get(key, str(default))
        return value.lower() in ('true', '1', 'yes', 'on')
        
    def get_list(self, key: str, separator: str = ',', default: list = None) -> list:
        """Get list configuration value"""
        if default is None:
            default = []
        value = self.get(key)
        if not value:
            return default
        return [item.strip() for item in value.split(separator)]
        
    @staticmethod
    def load_yaml(filepath: str) -> dict:
        """
        Load configuration from YAML file
        
        Args:
            filepath: Path to YAML file
            
        Returns:
            Configuration dictionary
        """
        with open(filepath, 'r') as f:
            return yaml.safe_load(f)
            
    def get_aws_config(self) -> dict:
        """Get AWS configuration"""
        return {
            'region': self.get('AWS_REGION', 'us-east-1'),
            'account_id': self.get('AWS_ACCOUNT_ID'),
            'profile': self.get('AWS_PROFILE'),
        }
        
    def get_redshift_config(self) -> dict:
        """Get Redshift configuration"""
        return {
            'host': self.get('REDSHIFT_HOST'),
            'port': self.get_int('REDSHIFT_PORT', 5439),
            'database': self.get('REDSHIFT_DATABASE'),
            'user': self.get('REDSHIFT_USER'),
            'password': self.get('REDSHIFT_PASSWORD'),
        }
        
    def get_s3_config(self) -> dict:
        """Get S3 configuration"""
        return {
            'data_lake_bucket': self.get('DATA_LAKE_BUCKET'),
            'logs_bucket': self.get('LOGS_BUCKET'),
        }
        
    def get_glue_config(self) -> dict:
        """Get Glue configuration"""
        return {
            'database_name': self.get('GLUE_DATABASE_NAME'),
            'crawler_schedule': self.get('GLUE_CRAWLER_SCHEDULE'),
        }


# Global config instance
config = ConfigLoader()
