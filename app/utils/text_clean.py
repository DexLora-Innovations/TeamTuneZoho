"""
Text cleaning and preprocessing utilities
"""
import re
from typing import Optional


def clean_text(text: str) -> str:
    """Clean and normalize text input."""
    if not text:
        return ""
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text.strip())
    
    # Remove special characters that might break processing
    text = re.sub(r'[\x00-\x1f\x7f-\x9f]', '', text)
    
    return text.strip()


def extract_mention(text: str) -> Optional[str]:
    """Extract @mention from text."""
    mention_pattern = r'@(\w+)'
    matches = re.findall(mention_pattern, text)
    return matches[0] if matches else None


def remove_mentions(text: str) -> str:
    """Remove @mentions from text."""
    return re.sub(r'@\w+\s*', '', text).strip()


def normalize_whitespace(text: str) -> str:
    """Normalize whitespace in text."""
    return ' '.join(text.split())


def truncate_text(text: str, max_length: int = 5000) -> str:
    """Truncate text to max length if needed."""
    if len(text) <= max_length:
        return text
    return text[:max_length] + "... [truncated]"





