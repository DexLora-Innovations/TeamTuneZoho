"""
HR document generators: leave letters, performance reviews, reports
"""
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger("WorkforceAIGhost.generators")


def generate_leave_letter_prompt(
    employee_name: str,
    leave_type: str,
    start_date: str,
    end_date: str,
    reason: str,
    language: str = "english"
) -> str:
    """Generate prompt for leave letter generation."""
    lang_note = "in Tamil" if language == "tamil" else "in Tanglish" if language == "tanglish" else "in English"
    
    prompt = f"""Generate a professional leave letter {lang_note} with the following details:

Employee Name: {employee_name}
Leave Type: {leave_type}
Start Date: {start_date}
End Date: {end_date}
Reason: {reason}

Requirements:
- Professional and respectful tone
- Include appropriate salutation and closing
- Mention leave dates clearly
- State reason concisely
- Request approval
- Format as a proper business letter

Generate the complete leave letter:"""
    
    return prompt


def generate_performance_review_prompt(
    employee_name: str,
    period: str,
    achievements: str,
    challenges: str,
    goals: str,
    language: str = "english"
) -> str:
    """Generate prompt for performance review."""
    lang_note = "in Tamil" if language == "tamil" else "in Tanglish" if language == "tanglish" else "in English"
    
    prompt = f"""Generate a comprehensive performance review {lang_note} for:

Employee: {employee_name}
Review Period: {period}
Key Achievements: {achievements}
Challenges Faced: {challenges}
Future Goals: {goals}

Requirements:
- Professional HR tone
- Balanced feedback (strengths and areas for improvement)
- Specific examples
- Actionable recommendations
- Constructive and supportive language
- Include rating justification (if applicable)

Generate the complete performance review:"""
    
    return prompt


def generate_manager_report_prompt(
    team_performance: str,
    key_metrics: str,
    challenges: str,
    recommendations: str,
    language: str = "english"
) -> str:
    """Generate prompt for manager team report."""
    lang_note = "in Tamil" if language == "tamil" else "in Tanglish" if language == "tanglish" else "in English"
    
    prompt = f"""Generate a professional manager team report {lang_note} covering:

Team Performance Summary: {team_performance}
Key Metrics: {key_metrics}
Challenges: {challenges}
Recommendations: {recommendations}

Requirements:
- Executive summary style
- Data-driven insights
- Clear structure with sections
- Action items
- Professional tone suitable for leadership
- Include timeline and priorities

Generate the complete manager report:"""
    
    return prompt


def generate_weekly_analytics_prompt(
    week_summary: str,
    metrics: Dict[str, Any],
    trends: str,
    highlights: str,
    language: str = "english"
) -> str:
    """Generate prompt for weekly analytics summary."""
    lang_note = "in Tamil" if language == "tamil" else "in Tanglish" if language == "tanglish" else "in English"
    
    metrics_str = "\n".join([f"- {k}: {v}" for k, v in metrics.items()])
    
    prompt = f"""Generate a comprehensive weekly analytics summary {lang_note}:

Week Summary: {week_summary}
Key Metrics:
{metrics_str}
Trends: {trends}
Highlights: {highlights}

Requirements:
- Clear visual structure (use markdown formatting)
- Data visualization descriptions
- Trend analysis
- Key insights
- Actionable recommendations
- Professional analytics tone

Generate the complete weekly analytics summary:"""
    
    return prompt


def generate_hr_explanation_prompt(
    question: str,
    context: str,
    language: str = "english"
) -> str:
    """Generate prompt for explaining HR situations."""
    lang_note = "in Tamil" if language == "tamil" else "in Tanglish" if language == "tanglish" else "in English"
    
    prompt = f"""Explain this HR situation {lang_note} in a clear, helpful, and professional manner:

Question/Topic: {question}
Context: {context}

Requirements:
- Clear and easy to understand
- Provide relevant examples
- Include policy references if applicable
- Actionable guidance
- Empathetic and supportive tone
- Address potential concerns
- Professional HR language

Provide a comprehensive explanation:"""
    
    return prompt


def generate_tone_rewrite_prompt(
    original_text: str,
    target_tone: str = "professional_hr",
    language: str = "english"
) -> str:
    """Generate prompt for tone rewriting."""
    lang_note = "in Tamil" if language == "tamil" else "in Tanglish" if language == "tanglish" else "in English"
    
    tone_descriptions = {
        "professional_hr": "professional, respectful, and appropriate for HR communications",
        "formal": "very formal and business-like",
        "friendly": "friendly but still professional",
        "empathetic": "empathetic, understanding, and supportive",
        "diplomatic": "diplomatic and tactful"
    }
    
    tone_desc = tone_descriptions.get(target_tone, "professional and appropriate")
    
    prompt = f"""Rewrite the following text {lang_note} with a {tone_desc} tone:

Original Text:
{original_text}

Requirements:
- Maintain the core message and meaning
- Apply {tone_desc} tone
- Keep it concise and clear
- Ensure it's appropriate for HR/ workplace context
- No loss of important information

Provide the rewritten text:"""
    
    return prompt


def generate_anonymous_feedback_prompt(
    feedback_text: str,
    category: str,
    language: str = "english"
) -> str:
    """Generate prompt for processing anonymous feedback."""
    lang_note = "in Tamil" if language == "tamil" else "in Tanglish" if language == "tanglish" else "in English"
    
    prompt = f"""Process this anonymous feedback {lang_note} and provide a professional summary:

Feedback Category: {category}
Feedback Text: {feedback_text}

Requirements:
- Summarize key points objectively
- Identify actionable items
- Note any concerns or positive aspects
- Maintain anonymity
- Professional and neutral tone
- Provide recommendations for follow-up if needed

Generate the processed feedback summary:"""
    
    return prompt





