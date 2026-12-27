"""
HR analysis functions: mood, burnout, conflict, productivity
"""
from typing import Dict, Any, Optional
from .language import detect_language
from .detectors import (
    detect_burnout_keywords,
    detect_stress_keywords,
    detect_conflict_keywords,
    detect_workload_keywords
)
from .utils import calculate_sentiment_score, extract_hr_context
import logging

logger = logging.getLogger("WorkforceAIGhost.analyzer")


def analyze_mood(text: str) -> Dict[str, Any]:
    """
    Analyze mood from text.
    Returns: {mood: "positive|neutral|negative", score: float, confidence: float}
    """
    sentiment_score = calculate_sentiment_score(text)
    
    if sentiment_score >= 0.3:
        mood = "positive"
    elif sentiment_score <= -0.3:
        mood = "negative"
    else:
        mood = "neutral"
    
    confidence = abs(sentiment_score)
    
    return {
        "mood": mood,
        "score": sentiment_score,
        "confidence": confidence
    }


def analyze_burnout_risk(text: str) -> Dict[str, Any]:
    """Analyze burnout risk from text."""
    burnout_result = detect_burnout_keywords(text)
    
    return {
        "risk_level": burnout_result["risk"],
        "score": burnout_result["score"],
        "indicators_found": len(burnout_result["indicators"])
    }


def analyze_stress_level(text: str) -> Dict[str, Any]:
    """Analyze stress level from text."""
    stress_result = detect_stress_keywords(text)
    
    return {
        "level": stress_result["level"],
        "score": stress_result["score"],
        "indicators_found": len(stress_result["indicators"])
    }


def analyze_conflict_risk(text: str) -> Dict[str, Any]:
    """Analyze conflict/relationship risk from text."""
    conflict_result = detect_conflict_keywords(text)
    
    return {
        "risk_level": conflict_result["risk"],
        "score": conflict_result["score"],
        "indicators_found": len(conflict_result["indicators"])
    }


def analyze_productivity(text: str) -> Dict[str, Any]:
    """
    Analyze productivity indicators from text.
    Returns: {score: float, tips: list, indicators: dict}
    """
    text_lower = text.lower()
    
    # Positive productivity indicators
    positive_indicators = [
        "productive", "efficient", "completed", "finished", "done",
        "progress", "achieved", "success", "accomplished"
    ]
    
    # Negative productivity indicators
    negative_indicators = [
        "delayed", "behind", "stuck", "blocked", "can't finish",
        "struggling", "difficulty", "challenge"
    ]
    
    pos_count = sum(1 for indicator in positive_indicators if indicator in text_lower)
    neg_count = sum(1 for indicator in negative_indicators if indicator in text_lower)
    
    # Calculate score (0 to 1)
    if pos_count + neg_count == 0:
        score = 0.5  # Neutral
    else:
        score = pos_count / (pos_count + neg_count * 2)  # Negative has more weight
        score = max(0.0, min(1.0, score))
    
    # Generate tips based on analysis
    tips = []
    if score < 0.4:
        tips.append("Consider breaking down tasks into smaller chunks")
        tips.append("Prioritize high-impact activities first")
        tips.append("Take regular breaks to maintain focus")
    elif score < 0.7:
        tips.append("Focus on completing one task at a time")
        tips.append("Use time-blocking for better organization")
    else:
        tips.append("Great job maintaining productivity!")
        tips.append("Keep up the good work and maintain work-life balance")
    
    return {
        "score": score,
        "tips": tips,
        "positive_indicators": pos_count,
        "negative_indicators": neg_count
    }


def analyze_workload_risk(text: str) -> Dict[str, Any]:
    """Analyze workload risk from text."""
    workload_result = detect_workload_keywords(text)
    
    return {
        "risk_level": workload_result["risk"],
        "score": workload_result["score"],
        "indicators_found": len(workload_result["indicators"])
    }


def comprehensive_hr_analysis(text: str) -> Dict[str, Any]:
    """
    Perform comprehensive HR analysis on text.
    Returns all analysis results in a single dict.
    """
    try:
        language_info = detect_language(text)
        mood_analysis = analyze_mood(text)
        burnout_analysis = analyze_burnout_risk(text)
        stress_analysis = analyze_stress_level(text)
        conflict_analysis = analyze_conflict_risk(text)
        productivity_analysis = analyze_productivity(text)
        workload_analysis = analyze_workload_risk(text)
        context = extract_hr_context(text)
        
        return {
            "language": language_info,
            "mood": mood_analysis,
            "burnout_risk": burnout_analysis,
            "stress_level": stress_analysis,
            "conflict_risk": conflict_analysis,
            "productivity": productivity_analysis,
            "workload_risk": workload_analysis,
            "context": context
        }
    except Exception as e:
        logger.error(f"Error in comprehensive_hr_analysis: {e}")
        return {
            "error": str(e),
            "language": {"language": "unknown", "confidence": 0.0},
            "mood": {"mood": "neutral", "score": 0.0},
            "burnout_risk": {"risk_level": "unknown", "score": 0.0},
            "stress_level": {"level": "unknown", "score": 0.0},
            "conflict_risk": {"risk_level": "unknown", "score": 0.0},
            "productivity": {"score": 0.5, "tips": []},
            "workload_risk": {"risk_level": "unknown", "score": 0.0}
        }





