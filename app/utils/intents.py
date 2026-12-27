"""
Strong intent classifier for HR bot
"""
import re
from typing import Dict, Optional, Tuple


def detect_intent(text: str) -> Tuple[str, str]:
    """
    Detect intent from text.
    Returns: (intent_type, extracted_text)
    """
    if not text:
        return ("hr_analysis", "")
    
    text_lower = text.lower().strip()
    original_text = text.strip()
    
    # Help menu
    if re.match(r'^\s*(help\s+bot|bot\s+help|menu|commands?)\s*$', text_lower):
        return ("help_menu", "")
    
    # Task breakdown
    if text_lower.startswith("task breakdown") or text_lower.startswith("breakdown task"):
        extracted = original_text.replace("task breakdown", "").replace("breakdown task", "").strip()
        if extracted:
            return ("task_breakdown", extracted)
        return ("task_breakdown", "")
    
    # Meeting summary
    if text_lower.startswith("meeting summary") or text_lower.startswith("summary meeting"):
        extracted = original_text.replace("meeting summary", "").replace("summary meeting", "").strip()
        if extracted:
            return ("meeting_summary", extracted)
        return ("meeting_summary", "")
    
    # Predict mood
    if text_lower.startswith("predict mood") or text_lower.startswith("mood predict"):
        extracted = original_text.replace("predict mood", "").replace("mood predict", "").strip()
        if extracted:
            return ("predict_mood", extracted)
        return ("predict_mood", "")
    
    # Mood week report
    if re.match(r'^\s*(mood\s+week\s+report|week\s+mood|mood\s+report)\s*$', text_lower):
        return ("mood_week_report", "")
    
    # Analytics summary
    if re.match(r'^\s*(analytics\s+summary|summary\s+analytics)\s*$', text_lower):
        return ("analytics_summary", "")
    
    # Trend
    if text_lower.strip() == "trend":
        return ("trend", "")
    
    # Workload check
    if text_lower.startswith("workload check") or text_lower.startswith("check workload"):
        extracted = original_text.replace("workload check", "").replace("check workload", "").strip()
        return ("workload_check", extracted or original_text)
    
    # Relationship check
    if text_lower.startswith("relationship check") or text_lower.startswith("check relationship"):
        extracted = original_text.replace("relationship check", "").replace("check relationship", "").strip()
        return ("relationship_check", extracted or original_text)
    
    # Wellness index
    if re.match(r'^\s*(wellness\s+index|index\s+wellness)\s*$', text_lower):
        return ("wellness_index", "")
    
    # Coach
    if text_lower.strip() == "coach":
        return ("coach", "")
    
    # Productivity tips
    if re.match(r'^\s*(productivity\s+tips?|tips?\s+productivity)\s*$', text_lower):
        return ("productivity_tips", "")
    
    # Productivity analysis
    if text_lower.startswith("productivity analysis") or text_lower.startswith("analyze productivity"):
        extracted = original_text.replace("productivity analysis", "").replace("analyze productivity", "").strip()
        return ("productivity_analysis", extracted or original_text)
    
    # Conflict check
    if text_lower.startswith("conflict check") or text_lower.startswith("check conflict"):
        extracted = original_text.replace("conflict check", "").replace("check conflict", "").strip()
        return ("conflict_check", extracted or original_text)
    
    # Mood analysis
    if text_lower.startswith("mood") and len(text_lower.split()) <= 5:
        extracted = original_text.replace("mood", "").strip()
        return ("mood_analysis", extracted or original_text)
    
    # Burnout analysis
    if text_lower.startswith("burnout"):
        extracted = original_text.replace("burnout", "").strip()
        return ("burnout_analysis", extracted or original_text)
    
    # Analyze
    if text_lower.startswith("analyze"):
        extracted = original_text.replace("analyze", "").strip()
        return ("hr_analyze", extracted or original_text)
    
    # Review
    if text_lower.startswith("review") and not text_lower.startswith("review summary"):
        extracted = original_text.replace("review", "").strip()
        return ("review", extracted or original_text)
    
    # Review summary
    if text_lower.startswith("review summary"):
        extracted = original_text.replace("review summary", "").strip()
        return ("review_summary", extracted or original_text)
    
    # Manager report
    if text_lower.startswith("manager report"):
        extracted = original_text.replace("manager report", "").strip()
        return ("manager_report", extracted or original_text)
    
    # Explain
    if text_lower.startswith("explain"):
        extracted = original_text.replace("explain", "").strip()
        return ("explain", extracted or original_text)
    
    # Anonymous feedback
    if text_lower.startswith("anonymous:"):
        extracted = original_text.replace("anonymous:", "").strip()
        return ("anonymous_feedback", extracted)
    
    # Default: HR analysis
    return ("hr_analysis", original_text)


def get_help_menu() -> str:
    """Get help menu text."""
    return """WorkforceAIGhost HR Assistant

HR Analysis
- analyze <text>
- conflict check <text>
- mood <text>
- burnout <text>

Productivity
- productivity tips
- productivity analysis

New Intelligence Features
- task breakdown <text>
- meeting summary <text>
- predict mood <text>
- mood week report

Analytics
- analytics summary
- trend
- workload check
- relationship check
- wellness index
- coach

Reports
- review <text>
- review summary <text>
- manager report <text>
- explain <text>

Privacy
- anonymous: <feedback>

Type any message for HR analysis and support."""





