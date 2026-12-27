"""
Utility functions for HR flows
"""
from typing import Dict, Any, Optional
import re


def extract_hr_context(text: str) -> Dict[str, Any]:
    """Extract HR-related context from text."""
    context = {
        "has_dates": bool(re.search(r'\d{1,2}[/-]\d{1,2}[/-]\d{2,4}', text)),
        "has_numbers": bool(re.search(r'\d+', text)),
        "has_names": bool(re.search(r'\b[A-Z][a-z]+ [A-Z][a-z]+\b', text)),
        "word_count": len(text.split()),
        "sentence_count": len(re.split(r'[.!?]+', text)),
        "has_questions": bool(re.search(r'\?', text)),
        "has_emotions": bool(re.search(r'(!|!!|!!!|feeling|feel)', text, re.IGNORECASE))
    }
    return context


def normalize_hr_term(term: str) -> str:
    """Normalize HR terminology."""
    term_lower = term.lower().strip()
    
    mappings = {
        "leave": ["vacation", "holiday", "day off", "time off"],
        "performance": ["appraisal", "review", "rating", "evaluation"],
        "feedback": ["suggestion", "comment", "input", "opinion"],
        "manager": ["supervisor", "lead", "boss", "head"]
    }
    
    for normalized, variants in mappings.items():
        if term_lower == normalized or term_lower in variants:
            return normalized
    
    return term_lower


def extract_entity(text: str, entity_type: str) -> Optional[str]:
    """Extract specific entities from text."""
    if entity_type == "date":
        date_pattern = r'\d{1,2}[/-]\d{1,2}[/-]\d{2,4}'
        match = re.search(date_pattern, text)
        return match.group() if match else None
    
    if entity_type == "duration":
        duration_pattern = r'(\d+)\s*(days?|weeks?|months?)'
        match = re.search(duration_pattern, text, re.IGNORECASE)
        return match.group() if match else None
    
    if entity_type == "reason":
        reason_keywords = ["because", "due to", "for", "reason"]
        for keyword in reason_keywords:
            if keyword in text.lower():
                parts = text.lower().split(keyword, 1)
                if len(parts) > 1:
                    return parts[1].strip()[:200]
        return None
    
    return None


def calculate_sentiment_score(text: str) -> float:
    """
    Calculate a simple sentiment score (-1 to 1).
    Negative: -1 to -0.3
    Neutral: -0.3 to 0.3
    Positive: 0.3 to 1
    """
    positive_words = [
        "good", "great", "excellent", "happy", "pleased", "satisfied",
        "thankful", "grateful", "excited", "wonderful", "amazing", "love"
    ]
    
    negative_words = [
        "bad", "terrible", "awful", "sad", "angry", "frustrated",
        "disappointed", "worried", "stressed", "anxious", "hate", "upset"
    ]
    
    text_lower = text.lower()
    words = text_lower.split()
    
    positive_count = sum(1 for word in words if word in positive_words)
    negative_count = sum(1 for word in words if word in negative_words)
    
    total_sentiment_words = positive_count + negative_count
    if total_sentiment_words == 0:
        return 0.0
    
    score = (positive_count - negative_count) / max(total_sentiment_words, 1)
    return max(-1.0, min(1.0, score))





