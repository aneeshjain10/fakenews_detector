"""
Text-based Fake News Detection Model
Uses HuggingFace Transformers (BERT/RoBERTa) for classification
"""

import re
import random
from datetime import datetime

# ============================================================
# NOTE: Real implementation mein ye imports uncomment karo:
# from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
# import torch
# import requests
# from bs4 import BeautifulSoup
# ============================================================

# Credible news sources list
CREDIBLE_SOURCES = [
    'bbc.com', 'reuters.com', 'apnews.com', 'ndtv.com',
    'thehindu.com', 'hindustantimes.com', 'timesofindia.com',
    'nytimes.com', 'theguardian.com', 'washingtonpost.com'
]

# Fake news red-flag keywords
RED_FLAG_KEYWORDS = [
    'BREAKING', 'SHOCKING', 'SECRET', 'EXPOSED', 'BANNED',
    'THEY DON\'T WANT YOU TO KNOW', 'SHARE BEFORE DELETED',
    'MIRACLE CURE', 'SCIENTISTS BAFFLED', '100% PROOF'
]

def extract_text_from_url(url: str) -> dict:
    """URL se text extract karta hai"""
    # Real implementation mein requests + BeautifulSoup use karo
    return {
        'title': 'Sample Article Title',
        'text': 'Sample article content...',
        'source': url.split('/')[2] if '//' in url else url,
        'published_date': str(datetime.now().date())
    }

def check_credibility_score(text: str, source: str = '') -> dict:
    """
    Text ki credibility check karta hai
    
    Real implementation mein:
    - BERT/RoBERTa model load karo
    - tokenizer = AutoTokenizer.from_pretrained('hamzab/roberta-fake-news-classifier')
    - model = AutoModelForSequenceClassification.from_pretrained(...)
    """
    
    score = 50  # Base score
    flags = []
    
    # Red flag keywords check
    text_upper = text.upper()
    found_flags = [kw for kw in RED_FLAG_KEYWORDS if kw in text_upper]
    if found_flags:
        score -= len(found_flags) * 8
        flags.append(f"Sensational keywords mili: {', '.join(found_flags[:3])}")
    
    # Source credibility check
    if source:
        if any(credible in source for credible in CREDIBLE_SOURCES):
            score += 25
            flags.append(f"✅ Credible source: {source}")
        else:
            score -= 10
            flags.append(f"⚠️ Unknown source: {source}")
    
    # Text length check (very short = suspicious)
    if len(text.split()) < 50:
        score -= 15
        flags.append("⚠️ Bahut chota article - details kam hain")
    
    # Exclamation marks check
    exclamations = text.count('!')
    if exclamations > 3:
        score -= exclamations * 2
        flags.append(f"⚠️ Zyada exclamation marks ({exclamations}) - emotional manipulation")
    
    # Clamp score between 0-100
    score = max(0, min(100, score))
    
    return {
        'score': score,
        'flags': flags
    }

def get_sentiment_analysis(text: str) -> dict:
    """Sentiment analysis - real mein transformers pipeline use karo"""
    # Simulated - real mein: classifier = pipeline("sentiment-analysis")
    negative_words = ['fake', 'lie', 'fraud', 'scam', 'corrupt', 'evil', 'dangerous']
    neg_count = sum(1 for word in negative_words if word in text.lower())
    
    if neg_count > 3:
        return {'label': 'NEGATIVE', 'score': 0.85}
    elif neg_count > 1:
        return {'label': 'NEGATIVE', 'score': 0.55}
    else:
        return {'label': 'NEUTRAL', 'score': 0.70}

def classify_with_bert(text: str) -> dict:
    """
    BERT se classification
    
    REAL IMPLEMENTATION:
    tokenizer = AutoTokenizer.from_pretrained('hamzab/roberta-fake-news-classifier')
    model = AutoModelForSequenceClassification.from_pretrained('hamzab/roberta-fake-news-classifier')
    
    inputs = tokenizer(text, return_tensors='pt', truncation=True, max_length=512)
    with torch.no_grad():
        outputs = model(**inputs)
    
    probs = torch.softmax(outputs.logits, dim=1)
    fake_prob = probs[0][1].item()
    """
    
    # Demo simulation - replace with real model
    credibility = check_credibility_score(text)
    fake_prob = (100 - credibility['score']) / 100
    
    return {
        'fake_probability': round(fake_prob, 3),
        'real_probability': round(1 - fake_prob, 3),
        'label': 'FAKE' if fake_prob > 0.5 else 'REAL'
    }

def analyze_text(text: str = '', url: str = '') -> dict:
    """Main function - text ya URL analyze karta hai"""
    
    source = ''
    article_data = {}
    
    # URL se text extract karo
    if url and not text:
        article_data = extract_text_from_url(url)
        text = article_data.get('text', '')
        source = article_data.get('source', '')
    
    if not text:
        return {'error': 'Analysis ke liye text nahi mila'}
    
    # BERT Classification
    classification = classify_with_bert(text)
    
    # Credibility Score
    credibility = check_credibility_score(text, source)
    
    # Sentiment
    sentiment = get_sentiment_analysis(text)
    
    # Final verdict
    fake_prob = classification['fake_probability']
    if fake_prob > 0.75:
        verdict = 'FAKE NEWS'
        verdict_color = 'danger'
        confidence = 'High'
    elif fake_prob > 0.5:
        verdict = 'POSSIBLY FAKE'
        verdict_color = 'warning'
        confidence = 'Medium'
    elif fake_prob > 0.3:
        verdict = 'POSSIBLY REAL'
        verdict_color = 'info'
        confidence = 'Medium'
    else:
        verdict = 'LIKELY REAL'
        verdict_color = 'success'
        confidence = 'High'
    
    return {
        'status': 'success',
        'type': 'text_analysis',
        'verdict': verdict,
        'verdict_color': verdict_color,
        'confidence': confidence,
        'fake_probability': f"{fake_prob * 100:.1f}%",
        'credibility_score': credibility['score'],
        'sentiment': sentiment['label'],
        'flags': credibility['flags'],
        'model_used': 'RoBERTa Fake News Classifier (Demo Mode)',
        'text_length': len(text.split()),
        'source': source or 'Direct Input',
        'analyzed_at': str(datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
    }
