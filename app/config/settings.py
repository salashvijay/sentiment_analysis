"""Project 3: Sentiment Analysis - Settings"""
import os, logging
from dataclasses import dataclass, field
from logging.handlers import RotatingFileHandler
from pathlib import Path

@dataclass
class DatabaseConfig:
    url: str = os.getenv('DATABASE_URL', 'sqlite:///sentiment.db')
    echo: bool = os.getenv('DATABASE_ECHO', 'False').lower() == 'true'
@dataclass
class NLPConfig:
    model_name: str = os.getenv('NLP_MODEL', 'distilbert-base-uncased')
    max_length: int = int(os.getenv('MAX_LENGTH', 512))
    batch_size: int = int(os.getenv('BATCH_SIZE', 32))
@dataclass
class AnalysisConfig:
    languages: str = os.getenv('LANGUAGES', 'english,spanish,french')
    topics_count: int = int(os.getenv('TOPICS_COUNT', 5))
@dataclass
class LoggingConfig:
    level: str = os.getenv('LOG_LEVEL', 'INFO')
    file_path: str = os.getenv('LOG_FILE_PATH', 'logs/sentiment.log')
@dataclass
class AppConfig:
    flask_host: str = os.getenv('FLASK_HOST', '0.0.0.0')
    flask_port: int = int(os.getenv('FLASK_PORT', 5003))
    debug: bool = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    secret_key: str = os.getenv('SECRET_KEY', 'dev-secret-key')
    database: DatabaseConfig = field(default_factory=DatabaseConfig)
    nlp: NLPConfig = field(default_factory=NLPConfig)
    analysis: AnalysisConfig = field(default_factory=AnalysisConfig)
    logging: LoggingConfig = field(default_factory=LoggingConfig)
    def __post_init__(self):
        Path(self.logging.file_path).parent.mkdir(parents=True, exist_ok=True)
        Path('data').mkdir(exist_ok=True)
        Path('logs').mkdir(exist_ok=True)
config = AppConfig()
