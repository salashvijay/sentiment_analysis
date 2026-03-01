"""Project 3: Sentiment Analysis - Database & Service"""
from datetime import datetime
from enum import Enum
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Text, Enum as SQLEnum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from app.config.settings import config
import logging

Base = declarative_base()
logger = logging.getLogger(__name__)

class Document(Base):
    __tablename__ = 'documents'
    id = Column(Integer, primary_key=True)
    doc_id = Column(String(100), unique=True, nullable=False)
    text = Column(Text, nullable=False)
    language = Column(String(20), default='english')
    source = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)
    processed = Column(Boolean, default=False)
    sentiments = relationship('Sentiment', back_populates='document')
    def to_dict(self):
        return {'doc_id': self.doc_id, 'language': self.language, 'processed': self.processed}

class Sentiment(Base):
    __tablename__ = 'sentiments'
    id = Column(Integer, primary_key=True)
    doc_id = Column(Integer, ForeignKey('documents.id'), nullable=False)
    sentiment = Column(String(20))  # positive, negative, neutral
    score = Column(Float)
    confidence = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)
    document = relationship('Document', back_populates='sentiments')
    def to_dict(self):
        return {'sentiment': self.sentiment, 'score': self.score, 'confidence': self.confidence}

class Emotion(Base):
    __tablename__ = 'emotions'
    id = Column(Integer, primary_key=True)
    doc_id = Column(Integer, ForeignKey('documents.id'), nullable=False)
    emotion = Column(String(50))  # joy, anger, fear, etc
    score = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)

class Topic(Base):
    __tablename__ = 'topics'
    id = Column(Integer, primary_key=True)
    topic_name = Column(String(255), unique=True, nullable=False)
    keywords = Column(Text)
    doc_count = Column(Integer, default=0)

class SentimentMetric(Base):
    __tablename__ = 'sentiment_metrics'
    id = Column(Integer, primary_key=True)
    metric_date = Column(DateTime, default=datetime.utcnow, unique=True)
    total_documents = Column(Integer, default=0)
    positive_count = Column(Integer, default=0)
    negative_count = Column(Integer, default=0)
    neutral_count = Column(Integer, default=0)
    avg_sentiment_score = Column(Float, default=0.0)
    def to_dict(self):
        return {
            'metric_date': self.metric_date.isoformat() if self.metric_date else None,
            'total_documents': self.total_documents,
            'positive_count': self.positive_count,
            'negative_count': self.negative_count,
            'neutral_count': self.neutral_count,
            'avg_sentiment_score': self.avg_sentiment_score
        }

def init_db(database_url):
    engine = create_engine(database_url, echo=config.database.echo)
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(bind=engine)
    return engine, SessionLocal

class SentimentService:
    def __init__(self, session):
        self.session = session
    def get_sentiment_summary(self):
        from sqlalchemy import func
        total = self.session.query(func.count(Sentiment.id)).scalar() or 0
        positive = self.session.query(func.count(Sentiment.id)).filter(Sentiment.sentiment == 'positive').scalar() or 0
        negative = self.session.query(func.count(Sentiment.id)).filter(Sentiment.sentiment == 'negative').scalar() or 0
        neutral = self.session.query(func.count(Sentiment.id)).filter(Sentiment.sentiment == 'neutral').scalar() or 0
        avg_score = self.session.query(func.avg(Sentiment.score)).scalar() or 0.0
        return {
            'total_documents': total,
            'positive': positive,
            'negative': negative,
            'neutral': neutral,
            'avg_sentiment_score': float(avg_score),
            'positive_pct': (positive/total*100) if total else 0
        }
    def get_trending_topics(self, limit=10):
        topics = self.session.query(Topic).order_by(Topic.doc_count.desc()).limit(limit).all()
        return [{'topic': t.topic_name, 'count': t.doc_count} for t in topics]
    def get_emotion_distribution(self):
        from sqlalchemy import func
        emotions = self.session.query(
            Emotion.emotion,
            func.count(Emotion.id).label('count'),
            func.avg(Emotion.score).label('avg_score')
        ).group_by(Emotion.emotion).all()
        return [{'emotion': e[0], 'count': e[1], 'avg_score': float(e[2])} for e in emotions]
