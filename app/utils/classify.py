"""
Text classification utilities
"""
import re
from typing import Dict, List, Optional


def classify_intent(text: str) -> str:
    """Classify user intent from text."""
    text_lower = text.lower()
    
    # Leave letter intent
    if any(keyword in text_lower for keyword in ['leave', 'vacation', 'sick', 'holiday', 'day off']):
        return "leave_request"
    
    # Performance review intent
    if any(keyword in text_lower for keyword in ['performance', 'review', 'appraisal', 'rating']):
        return "performance_review"
    
    # Manager report intent
    if any(keyword in text_lower for keyword in ['manager', 'team report', 'weekly report', 'status']):
        return "manager_report"
    
    # Feedback intent
    if any(keyword in text_lower for keyword in ['feedback', 'suggestion', 'complaint', 'anonymous']):
        return "feedback"
    
    # Analytics intent
    if any(keyword in text_lower for keyword in ['analytics', 'summary', 'statistics', 'trends']):
        return "analytics"
    
    # HR explanation intent
    if any(keyword in text_lower for keyword in ['explain', 'help', 'what is', 'how to', 'clarify']):
        return "explain_hr"
    
    # General chat
    return "general_chat"


def extract_keywords(text: str, min_length: int = 3) -> List[str]:
    """Extract keywords from text."""
    words = re.findall(r'\b\w+\b', text.lower())
    return [w for w in words if len(w) >= min_length]


def is_question(text: str) -> bool:
    """Check if text is a question."""
    question_patterns = [
        r'\?',
        r'^what',
        r'^how',
        r'^why',
        r'^when',
        r'^where',
        r'^who',
        r'^can you',
        r'^could you',
        r'^would you',
        r'^is it',
        r'^are you',
    ]
    text_lower = text.lower().strip()
    return any(re.match(pattern, text_lower) for pattern in question_patterns)


def detect_urgency(text: str) -> str:
    """Detect urgency level in text."""
    text_lower = text.lower()
    
    high_urgency_keywords = ['urgent', 'asap', 'immediately', 'emergency', 'critical', 'important']
    if any(keyword in text_lower for keyword in high_urgency_keywords):
        return "high"
    
    medium_urgency_keywords = ['soon', 'today', 'quickly', 'priority']
    if any(keyword in text_lower for keyword in medium_urgency_keywords):
        return "medium"
    
    return "low"





