"""
Analytics processor for HR metrics and reports
"""
from typing import Dict, Any, Optional
from app.gemini_service import send_to_gemini
from app.database.mongo import get_message_logs_collection
import logging
from datetime import datetime, timedelta

logger = logging.getLogger("WorkforceAIGhost.analytics")


async def process_analytics_summary() -> str:
    """Generate analytics summary."""
    prompt = """Generate a comprehensive HR analytics summary report covering:

1. Overall Team Wellness
2. Mood Trends
3. Stress Indicators
4. Productivity Metrics
5. Risk Factors
6. Key Insights
7. Recommendations

Format as a structured report with clear sections and actionable insights. Use data-driven language."""

    try:
        result = send_to_gemini(prompt, temperature=0.7)
        
        if result.get("success"):
            response = result.get("response", "")
            if response:
                return f"Analytics Summary:\n\n{response}"
            else:
                return "Analytics Summary:\n\nUnable to generate summary at this time. Please try again later."
        else:
            error = result.get("error", "Unknown error")
            logger.error(f"Gemini error in analytics summary: {error}")
            return f"Analytics Summary:\n\nError generating summary: {error}"
    
    except Exception as e:
        logger.error(f"Exception in analytics summary: {e}", exc_info=True)
        return "Analytics Summary:\n\nError processing request. Please try again later."


async def process_trend() -> str:
    """Generate trend analysis."""
    prompt = """Analyze and present HR trends covering:

1. Mood Trend Analysis
2. Stress Trend Pattern
3. Burnout Risk Trends
4. Productivity Trends
5. Engagement Patterns
6. Trend Predictions
7. Action Items

Format as a clear trend report with visual descriptions and insights."""

    try:
        result = send_to_gemini(prompt, temperature=0.7)
        
        if result.get("success"):
            response = result.get("response", "")
            if response:
                return f"Trend Analysis:\n\n{response}"
            else:
                return "Trend Analysis:\n\nUnable to generate trend analysis at this time."
        else:
            error = result.get("error", "Unknown error")
            logger.error(f"Gemini error in trend: {error}")
            return f"Trend Analysis:\n\nError: {error}"
    
    except Exception as e:
        logger.error(f"Exception in trend: {e}", exc_info=True)
        return "Trend Analysis:\n\nError processing request."


async def process_workload_check(text: str) -> str:
    """Check workload from text."""
    if not text or not text.strip():
        text = "general workload assessment"
    
    prompt = f"""Assess workload from this information:

"{text}"

Provide workload assessment with:
1. Workload Level (low/medium/high/overloaded)
2. Key Indicators
3. Risk Assessment
4. Recommendations
5. Action Items

Format clearly."""
    
    try:
        result = send_to_gemini(prompt, temperature=0.7)
        
        if result.get("success"):
            response = result.get("response", "")
            if response:
                return f"Workload Check:\n\n{response}"
            else:
                return "Workload Check:\n\nUnable to assess workload. Please provide more details."
        else:
            error = result.get("error", "Unknown error")
            logger.error(f"Gemini error in workload check: {error}")
            return f"Workload Check:\n\nError: {error}"
    
    except Exception as e:
        logger.error(f"Exception in workload check: {e}", exc_info=True)
        return "Workload Check:\n\nError processing request."


async def process_relationship_check(text: str) -> str:
    """Check relationship/team dynamics."""
    if not text or not text.strip():
        text = "general relationship assessment"
    
    prompt = f"""Assess relationship and team dynamics from:

"{text}"

Provide relationship assessment with:
1. Relationship Health (good/needs attention/concern)
2. Team Dynamics Indicators
3. Conflict Risk
4. Collaboration Assessment
5. Recommendations
6. Action Items

Format clearly."""
    
    try:
        result = send_to_gemini(prompt, temperature=0.7)
        
        if result.get("success"):
            response = result.get("response", "")
            if response:
                return f"Relationship Check:\n\n{response}"
            else:
                return "Relationship Check:\n\nUnable to assess relationships. Please provide more details."
        else:
            error = result.get("error", "Unknown error")
            logger.error(f"Gemini error in relationship check: {error}")
            return f"Relationship Check:\n\nError: {error}"
    
    except Exception as e:
        logger.error(f"Exception in relationship check: {e}", exc_info=True)
        return "Relationship Check:\n\nError processing request."


async def process_wellness_index() -> str:
    """Generate wellness index."""
    prompt = """Generate a comprehensive Wellness Index report covering:

1. Overall Wellness Score (0-100)
2. Physical Wellness
3. Mental Wellness
4. Emotional Wellness
5. Work-Life Balance
6. Social Wellness
7. Improvement Recommendations
8. Action Plan

Format as a structured wellness index report."""
    
    try:
        result = send_to_gemini(prompt, temperature=0.7)
        
        if result.get("success"):
            response = result.get("response", "")
            if response:
                return f"Wellness Index:\n\n{response}"
            else:
                return "Wellness Index:\n\nUnable to generate wellness index at this time."
        else:
            error = result.get("error", "Unknown error")
            logger.error(f"Gemini error in wellness index: {error}")
            return f"Wellness Index:\n\nError: {error}"
    
    except Exception as e:
        logger.error(f"Exception in wellness index: {e}", exc_info=True)
        return "Wellness Index:\n\nError processing request."


async def process_coach() -> str:
    """Provide coaching guidance."""
    prompt = """Act as an HR coach and provide:

1. Coaching Guidance
2. Professional Development Tips
3. Skill Building Recommendations
4. Career Growth Advice
5. Work Performance Strategies
6. Personalized Action Plan

Format as supportive coaching advice."""
    
    try:
        result = send_to_gemini(prompt, temperature=0.8)
        
        if result.get("success"):
            response = result.get("response", "")
            if response:
                return f"HR Coach:\n\n{response}"
            else:
                return "HR Coach:\n\nUnable to provide coaching at this time."
        else:
            error = result.get("error", "Unknown error")
            logger.error(f"Gemini error in coach: {error}")
            return f"HR Coach:\n\nError: {error}"
    
    except Exception as e:
        logger.error(f"Exception in coach: {e}", exc_info=True)
        return "HR Coach:\n\nError processing request."


async def process_mood_week_report() -> str:
    """Generate mood week report."""
    prompt = """Generate a Mood Week Report with:

1. Day-by-Day Breakdown:
   - Monday: [mood] [score 0-1]
   - Tuesday: [mood] [score 0-1]
   - Wednesday: [mood] [score 0-1]
   - Thursday: [mood] [score 0-1]
   - Friday: [mood] [score 0-1]
   - Weekend: [mood] [score 0-1]

2. Weekly Trend Analysis
3. Average Mood Score
4. Peak and Low Days
5. Pattern Insights
6. Recommendations

Format clearly with day breakdown."""
    
    try:
        result = send_to_gemini(prompt, temperature=0.7)
        
        if result.get("success"):
            response = result.get("response", "")
            if response:
                return f"Mood Week Report:\n\n{response}"
            else:
                return "Mood Week Report:\n\nUnable to generate report at this time."
        else:
            error = result.get("error", "Unknown error")
            logger.error(f"Gemini error in mood week report: {error}")
            return f"Mood Week Report:\n\nError: {error}"
    
    except Exception as e:
        logger.error(f"Exception in mood week report: {e}", exc_info=True)
        return "Mood Week Report:\n\nError processing request."


async def process_productivity_tips() -> str:
    """Generate productivity tips."""
    prompt = """Provide actionable productivity tips covering:

1. Time Management Strategies
2. Focus Techniques
3. Task Prioritization
4. Energy Management
5. Distraction Minimization
6. Workflow Optimization
7. Quick Wins

Format as practical, actionable tips."""
    
    try:
        result = send_to_gemini(prompt, temperature=0.8)
        
        if result.get("success"):
            response = result.get("response", "")
            if response:
                return f"Productivity Tips:\n\n{response}"
            else:
                return "Productivity Tips:\n\nUnable to generate tips at this time."
        else:
            error = result.get("error", "Unknown error")
            logger.error(f"Gemini error in productivity tips: {error}")
            return f"Productivity Tips:\n\nError: {error}"
    
    except Exception as e:
        logger.error(f"Exception in productivity tips: {e}", exc_info=True)
        return "Productivity Tips:\n\nError processing request."




