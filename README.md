# Sentiment Analysis Platform

**ML Portfolio Project**: NLP-powered sentiment and emotion analysis with topic modeling.

## Features
- ✅ Multi-language sentiment analysis (BERT/DistilBERT)
- ✅ Emotion detection (joy, anger, sadness, etc.)
- ✅ Topic modeling and extraction
- ✅ Document source tracking
- ✅ Confidence scoring
- ✅ Interactive sentiment dashboard
- ✅ REST API (10+ endpoints)

## Quick Start
```bash
bash setup.sh
python run.py
```

## API Endpoints
- `GET /api/health` - Health check
- `GET /api/summary` - Sentiment distribution
- `GET /api/topics` - Trending topics
- `GET /api/emotions` - Emotion breakdown
- `GET /api/documents` - Recent documents
- `GET /api/high-confidence` - High-confidence sentiments
- `GET /api/languages` - Language stats
- `GET /api/sources` - Source analysis
- `POST /api/analyze` - Queue document for analysis

## Docker Deployment
```bash
docker build -t sentiment-analysis .
docker run -p 5003:5003 sentiment-analysis
```

## Models
- BERT/DistilBERT: sentiment & emotion classification
- Topic Modeling: LDA or LLM-based extraction

## Database Schema
- Documents: text, language, source, processing status
- Sentiment: polarity, confidence, timestamp
- Emotions: emotion type, confidence scores
- Topics: keywords, document associations
