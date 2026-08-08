"""
Configuration settings for the Startup Job Search Agent
"""
import os
from typing import Dict, Any

CONFIG: Dict[str, Any] = {
    'email': {
        'recipient': os.getenv('RECIPIENT_EMAIL', 'Ellegentic@gmail.com'),
        'sender': os.getenv('SENDER_EMAIL', ''),
        'smtp_server': os.getenv('SMTP_SERVER', 'smtp.gmail.com'),
        'smtp_port': int(os.getenv('SMTP_PORT', '587')),
        'password': os.getenv('EMAIL_PASSWORD', ''),
    },
    'search': {
        'num_startups': 50,
        'min_revenue': 100000,
        'job_sources': [
            'lever.co',
            'greenhouse.io',
            'ashbyhq.com',
            'workable.com'
        ],
    },
    'apis': {
        'crunchbase_key': os.getenv('CRUNCHBASE_API_KEY', ''),
        'serp_api_key': os.getenv('SERP_API_KEY', ''),
    },
    'schedule': {
        'run_time': '06:00',
        'timezone': 'America/New_York',
    },
    'cache': {
        'directory': os.path.join(os.path.dirname(__file__), 'cache'),
        'max_age_days': 1,
    }
}

def get_config(key: str, default: Any = None) -> Any:
    """Get configuration value by dot notation key"""
    keys = key.split('.')
    value = CONFIG
    for k in keys:
        if isinstance(value, dict):
            value = value.get(k, default)
        else:
            return default
    return value
