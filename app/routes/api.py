"""Sentiment Analysis API"""
from flask import Blueprint, jsonify, request
from app.services.sentiment_service import SentimentServiceImpl

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/health', methods=['GET'])
def health(): return jsonify({'status': 'healthy'}), 200

@api_bp.route('/summary', methods=['GET'])
def summary():
    from app import db
    return jsonify(SentimentServiceImpl(db.session).get_sentiment_summary()), 200

@api_bp.route('/topics', methods=['GET'])
def topics():
    from app import db
    limit = request.args.get('limit', 10, type=int)
    return jsonify(SentimentServiceImpl(db.session).get_trending_topics(limit)), 200

@api_bp.route('/emotions', methods=['GET'])
def emotions():
    from app import db
    return jsonify(SentimentServiceImpl(db.session).get_emotion_distribution()), 200

@api_bp.route('/documents', methods=['GET'])
def documents():
    from app import db
    limit = request.args.get('limit', 20, type=int)
    return jsonify(SentimentServiceImpl(db.session).get_recent_documents(limit)), 200

@api_bp.route('/sentiment-trend', methods=['GET'])
def trend():
    from app import db
    days = request.args.get('days', 7, type=int)
    return jsonify(SentimentServiceImpl(db.session).get_daily_sentiment_trend(days)), 200

@api_bp.route('/high-confidence', methods=['GET'])
def high_conf():
    from app import db
    threshold = request.args.get('threshold', 0.85, type=float)
    return jsonify(SentimentServiceImpl(db.session).get_high_confidence_sentiments(threshold)), 200

@api_bp.route('/languages', methods=['GET'])
def languages():
    from app import db
    return jsonify(SentimentServiceImpl(db.session).get_language_distribution()), 200

@api_bp.route('/sources', methods=['GET'])
def sources():
    from app import db
    return jsonify(SentimentServiceImpl(db.session).get_source_analysis()), 200

@api_bp.route('/analyze', methods=['POST'])
def analyze():
    from app import db
    data = request.get_json()
    return jsonify({'result': 'Analysis queued', 'id': 1}), 202
