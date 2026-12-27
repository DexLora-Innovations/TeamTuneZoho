"""
HR analysis processor
"""
from typing import Dict, Any
from app.gemini_service import send_to_gemini
from app.hr_flows.analyzer import comprehensive_hr_analysis
from app.hr_flows.language import detect_language, get_language_for_gemini
import logging

logger = logging.getLogger("WorkforceAIGhost.hr_analysis")


async def process_hr_analysis(text: str, analysis_type: str = "comprehensive") -> str:
    """
    Process HR analysis request.
    
    analysis_type: "comprehensive", "mood", "burnout", "stress", "conflict", "productivity"
    """
    if not text or not text.strip():
        return "Please provide text for HR analysis. Example: 'I'm feeling very stressed about the upcoming deadline'"
    
    # Detect language
    lang_info = detect_language(text)
    detected_language = lang_info.get("language", "english")
    lang_for_gemini = get_language_for_gemini(text)
    
    # Perform local analysis first
    local_analysis = comprehensive_hr_analysis(text)
    
    # Build analysis summary
    mood = local_analysis.get("mood", {}).get("mood", "neutral")
    mood_score = local_analysis.get("mood", {}).get("score", 0.0)
    burnout_risk = local_analysis.get("burnout_risk", {}).get("risk_level", "unknown")
    stress_level = local_analysis.get("stress_level", {}).get("level", "unknown")
    conflict_risk = local_analysis.get("conflict_risk", {}).get("risk_level", "unknown")
    productivity_score = local_analysis.get("productivity", {}).get("score", 0.5)
    
    # Create prompt based on analysis type
    if analysis_type == "mood":
        prompt = f"""Analyze the mood in this message (respond in {lang_for_gemini}):

"{text}"

Local Analysis:
- Mood: {mood}
- Mood Score: {mood_score:.2f}

Provide a detailed mood analysis with:
1. Primary mood (positive/neutral/negative)
2. Confidence score
3. Emotional indicators found
4. Brief explanation
5. Supportive response

Format clearly with sections."""
    
    elif analysis_type == "burnout":
        prompt = f"""Assess burnout risk in this message (respond in {lang_for_gemini}):

"{text}"

Local Analysis:
- Burnout Risk: {burnout_risk}

Provide detailed burnout assessment:
1. Risk level (low/medium/high)
2. Specific indicators found
3. Explanation
4. Warning signs
5. Recommendations to prevent/manage burnout

Format clearly with sections."""
    
    elif analysis_type == "conflict_check":
        prompt = f"""Check for conflict/relationship risks in this message (respond in {lang_for_gemini}):

"{text}"

Local Analysis:
- Conflict Risk: {conflict_risk}

Provide detailed conflict analysis:
1. Risk level (low/medium/high)
2. Relationship indicators
3. Potential concerns
4. Recommendations
5. Supportive guidance

Format clearly with sections."""
    
    elif analysis_type == "productivity_analysis":
        prompt = f"""Analyze productivity in this message (respond in {lang_for_gemini}):

"{text}"

Local Analysis:
- Productivity Score: {productivity_score:.2f}

Provide detailed productivity analysis:
1. Productivity score (0-1)
2. Current state assessment
3. Productivity indicators
4. Actionable tips to improve
5. Recommendations

Format clearly with sections."""
    
    else:  # comprehensive
        prompt = f"""Perform comprehensive HR analysis on this message (respond in {lang_for_gemini}):

"{text}"

Local Analysis Summary:
- Mood: {mood} (score: {mood_score:.2f})
- Burnout Risk: {burnout_risk}
- Stress Level: {stress_level}
- Conflict Risk: {conflict_risk}
- Productivity Score: {productivity_score:.2f}

Provide comprehensive HR insights:
1. Mood Analysis (positive/neutral/negative with confidence)
2. Burnout Risk Assessment (low/medium/high with indicators)
3. Stress Level Analysis (low/medium/high with reasons)
4. Conflict/Relationship Risk (low/medium/high)
5. Productivity Score (0-1 with actionable tips)
6. Key Concerns or Highlights
7. Recommended Actions
8. Supportive HR Response

Format clearly with sections. Be empathetic and professional."""
    
    try:
        result = send_to_gemini(prompt, temperature=0.7)
        
        if result.get("success"):
            response = result.get("response", "")
            if response:
                return response
            else:
                return generate_fallback_hr_response(text, mood, burnout_risk, stress_level)
        else:
            error = result.get("error", "Unknown error")
            logger.error(f"Gemini error in HR analysis: {error}")
            return generate_fallback_hr_response(text, mood, burnout_risk, stress_level)
    
    except Exception as e:
        logger.error(f"Exception in HR analysis: {e}", exc_info=True)
        return generate_fallback_hr_response(text, mood, burnout_risk, stress_level)


def generate_fallback_hr_response(text: str, mood: str, burnout_risk: str, stress_level: str) -> str:
    """Generate fallback HR response when Gemini fails."""
    response = "HR Analysis:\n\n"
    
    response += f"Mood: {mood.title()}\n"
    response += f"Burnout Risk: {burnout_risk.title()}\n"
    response += f"Stress Level: {stress_level.title()}\n\n"
    
    if burnout_risk == "high" or stress_level == "high":
        response += "I notice you might be experiencing some challenges. Consider:\n"
        response += "- Taking regular breaks\n"
        response += "- Discussing workload with your manager\n"
        response += "- Practicing stress management techniques\n"
    
    response += "\nI'm here to support you. Please share more details if you'd like additional guidance."
    
    return response




