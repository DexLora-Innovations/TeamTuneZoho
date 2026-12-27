"""
Text processing utilities
"""
import re
from typing import Optional


def clean_text(text: str) -> str:
    """Clean and normalize text."""
    if not text:
        return ""
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text.strip())
    
    # Remove special control characters
    text = re.sub(r'[\x00-\x1f\x7f-\x9f]', '', text)
    
    return text.strip()


def remove_mentions(text: str) -> str:
    """Remove @mentions from text."""
    return re.sub(r'@\w+\s*', '', text).strip()


def extract_command(text: str, command: str) -> Optional[str]:
    """Extract text after a command."""
    text_lower = text.lower()
    command_lower = command.lower()
    
    if command_lower in text_lower:
        parts = text.split(command, 1)
        if len(parts) > 1:
            return parts[1].strip()
    
    return None


def normalize_whitespace(text: str) -> str:
    """Normalize whitespace."""
    return ' '.join(text.split())


def truncate_text(text: str, max_length: int = 5000) -> str:
    """Truncate text if too long."""
    if len(text) <= max_length:
        return text
    return text[:max_length] + "... [truncated]"





