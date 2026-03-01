"""Sentiment Analysis Service"""
from datetime import datetime, timedelta
from sqlalchemy import func, desc

class SentimentServiceImpl:
    def __init__(self, session): self.session = session
    def get_sentiment_summary(self):
        from app.config.settings import Sentiment, Document
        positive = self.session.query(func.count(Sentiment.id)).filter(Sentiment.sentiment == 'positive').scalar() or 0
        negative = self.session.query(func.count(Sentiment.id)).filter(Sentiment.sentiment == 'negative').scalar() or 0
        neutral = self.session.query(func.count(Sentiment.id)).filter(Sentiment.sentiment == 'neutral').scalar() or 0
        total = self.session.query(func.count(Document.id)).scalar() or 0
        return {'total_docs': total, 'positive': positive, 'negative': negative, 'neutral': neutral}
    def get_trending_topics(self, limit=10):
        from app.config.settings import Topic
        topics = self.session.query(Topic).order_by(desc(Topic.doc_count)).limit(limit).all()
        return [{'topic': t.topic_name, 'keywords': t.keywords, 'doc_count': t.doc_count} for t in topics]
    def get_emotion_distribution(self):
        from app.config.settings import Emotion
        emotions = self.session.query(Emotion.emotion, func.count(Emotion.id)).group_by(Emotion.emotion).all()
        return {emo: count for emo, count in emotions}
    def get_recent_documents(self, limit=20):
        from app.config.settings import Document
        docs = self.session.query(Document).order_by(desc(Document.id)).limit(limit).all()
        return [{'id': d.id, 'source': d.source, 'language': d.language, 'processed': d.processed} for d in docs]
    def get_daily_sentiment_trend(self, days=7):
        from app.config.settings import Sentiment, Document
        start = datetime.utcnow() - timedelta(days=days)
        daily = self.session.query(func.date(Document.id), func.count(Sentiment.id)).group_by(func.date(Document.id)).all()
        return [{'date': str(d[0]), 'count': d[1]} for d in daily]
    def get_high_confidence_sentiments(self, threshold=0.85, limit=20):
        from app.config.settings import Sentiment
        high_conf = self.session.query(Sentiment).filter(Sentiment.confidence >= threshold).order_by(desc(Sentiment.confidence)).limit(limit).all()
        return [{'sentiment': s.sentiment, 'confidence': float(s.confidence)} for s in high_conf]
    def get_language_distribution(self):
        from app.config.settings import Document
        langs = self.session.query(Document.language, func.count(Document.id)).group_by(Document.language).all()
        return {lang: count for lang, count in langs}
    def get_source_analysis(self):
        from app.config.settings import Document, Sentiment
        sources = self.session.query(Document.source, func.count(Sentiment.id)).join(Sentiment).group_by(Document.source).all()
        return [{'source': s[0], 'sentiments': s[1]} for s in sources]
