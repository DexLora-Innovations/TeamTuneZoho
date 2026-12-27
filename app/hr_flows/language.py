"""
Language detection for Tamil, English, and Tanglish
"""
import re
from typing import Dict, Tuple


TAMIL_CHARS = r'[\u0B80-\u0BFF]'
ENGLISH_CHARS = r'[a-zA-Z]'


def detect_language(text: str) -> Dict[str, any]:
    """
    Detect language: Tamil, English, or Tanglish (mixed).
    Returns dict with language, confidence, and breakdown.
    """
    if not text or not text.strip():
        return {
            "language": "unknown",
            "confidence": 0.0,
            "tamil_ratio": 0.0,
            "english_ratio": 0.0,
            "other_ratio": 0.0
        }
    
    # Count characters
    total_chars = len(text)
    if total_chars == 0:
        total_chars = 1
    
    tamil_chars = len(re.findall(TAMIL_CHARS, text))
    english_chars = len(re.findall(ENGLISH_CHARS, text))
    other_chars = total_chars - tamil_chars - english_chars
    
    tamil_ratio = tamil_chars / total_chars
    english_ratio = english_chars / total_chars
    other_ratio = other_chars / total_chars
    
    # Determine language
    if tamil_ratio > 0.3 and english_ratio > 0.2:
        language = "tanglish"
        confidence = min(tamil_ratio + english_ratio, 1.0)
    elif tamil_ratio > 0.5:
        language = "tamil"
        confidence = tamil_ratio
    elif english_ratio > 0.7:
        language = "english"
        confidence = english_ratio
    elif english_ratio > 0.3:
        language = "english"
        confidence = english_ratio * 0.8
    else:
        language = "unknown"
        confidence = max(tamil_ratio, english_ratio)
    
    return {
        "language": language,
        "confidence": confidence,
        "tamil_ratio": tamil_ratio,
        "english_ratio": english_ratio,
        "other_ratio": other_ratio
    }


def is_tamil(text: str) -> bool:
    """Check if text contains Tamil characters."""
    return bool(re.search(TAMIL_CHARS, text))


def is_tanglish(text: str) -> bool:
    """Check if text is Tanglish (mixed Tamil and English)."""
    lang_info = detect_language(text)
    return lang_info["language"] == "tanglish"


def get_language_for_gemini(text: str) -> str:
    """Get language identifier for Gemini prompts."""
    lang_info = detect_language(text)
    lang = lang_info["language"]
    
    if lang == "tanglish":
        return "Tanglish (mixed Tamil and English)"
    elif lang == "tamil":
        return "Tamil"
    elif lang == "english":
        return "English"
    else:
        return "English (default)"





