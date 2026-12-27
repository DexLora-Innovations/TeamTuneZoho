"""
HR risk detectors: burnout, stress, conflict, workload
"""
import re
from typing import Dict, Tuple


def detect_burnout_keywords(text: str) -> Dict[str, any]:
    """Detect burnout risk indicators in text."""
    text_lower = text.lower()
    
    burnout_keywords = {
        "exhausted": 0.8,
        "burnout": 1.0,
        "burned out": 1.0,
        "overwhelmed": 0.7,
        "can't continue": 0.9,
        "too much": 0.6,
        "can't handle": 0.8,
        "tired": 0.5,
        "drained": 0.7,
        "demotivated": 0.7,
        "no energy": 0.8,
        "want to quit": 0.9,
        "giving up": 0.8
    }
    
    matches = []
    for keyword, score in burnout_keywords.items():
        if keyword in text_lower:
            matches.append(score)
    
    if not matches:
        return {"risk": "low", "score": 0.0, "indicators": []}
    
    max_score = max(matches)
    avg_score = sum(matches) / len(matches)
    
    if max_score >= 0.9 or avg_score >= 0.8:
        risk = "high"
    elif max_score >= 0.7 or avg_score >= 0.6:
        risk = "medium"
    else:
        risk = "low"
    
    return {
        "risk": risk,
        "score": max_score,
        "indicators": matches
    }


def detect_stress_keywords(text: str) -> Dict[str, any]:
    """Detect stress level indicators."""
    text_lower = text.lower()
    
    stress_keywords = {
        "stressed": 0.8,
        "stress": 0.7,
        "anxious": 0.8,
        "anxiety": 0.7,
        "worried": 0.6,
        "pressure": 0.7,
        "deadline": 0.5,
        "urgent": 0.6,
        "panic": 0.9,
        "nervous": 0.7,
        "tense": 0.7,
        "overwhelming": 0.8
    }
    
    matches = []
    for keyword, score in stress_keywords.items():
        if keyword in text_lower:
            matches.append(score)
    
    if not matches:
        return {"level": "low", "score": 0.0, "indicators": []}
    
    max_score = max(matches)
    count = len(matches)
    
    if max_score >= 0.8 or count >= 3:
        level = "high"
    elif max_score >= 0.6 or count >= 2:
        level = "medium"
    else:
        level = "low"
    
    return {
        "level": level,
        "score": max_score,
        "indicators": matches
    }


def detect_conflict_keywords(text: str) -> Dict[str, any]:
    """Detect conflict/relationship risk indicators."""
    text_lower = text.lower()
    
    conflict_keywords = {
        "conflict": 0.9,
        "argue": 0.8,
        "disagreement": 0.7,
        "issue with": 0.6,
        "problem with": 0.6,
        "don't like": 0.5,
        "unhappy with": 0.6,
        "frustrated with": 0.7,
        "angry": 0.8,
        "upset": 0.6,
        "complaint": 0.7,
        "not working well": 0.6
    }
    
    matches = []
    for keyword, score in conflict_keywords.items():
        if keyword in text_lower:
            matches.append(score)
    
    if not matches:
        return {"risk": "low", "score": 0.0, "indicators": []}
    
    max_score = max(matches)
    
    if max_score >= 0.8:
        risk = "high"
    elif max_score >= 0.6:
        risk = "medium"
    else:
        risk = "low"
    
    return {
        "risk": risk,
        "score": max_score,
        "indicators": matches
    }


def detect_workload_keywords(text: str) -> Dict[str, any]:
    """Detect workload risk indicators."""
    text_lower = text.lower()
    
    workload_keywords = {
        "too much work": 0.9,
        "overloaded": 0.9,
        "too many tasks": 0.8,
        "can't finish": 0.8,
        "behind schedule": 0.7,
        "too busy": 0.7,
        "no time": 0.6,
        "swamped": 0.8,
        "overwhelmed": 0.7
    }
    
    matches = []
    for keyword, score in workload_keywords.items():
        if keyword in text_lower:
            matches.append(score)
    
    if not matches:
        return {"risk": "low", "score": 0.0, "indicators": []}
    
    max_score = max(matches)
    
    if max_score >= 0.8:
        risk = "high"
    elif max_score >= 0.6:
        risk = "medium"
    else:
        risk = "low"
    
    return {
        "risk": risk,
        "score": max_score,
        "indicators": matches
    }





