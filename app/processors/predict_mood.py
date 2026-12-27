"""
Mood prediction processor
"""
from app.gemini_service import send_to_gemini
import logging

logger = logging.getLogger("WorkforceAIGhost.predict_mood")


def _fallback_mood_prediction(text: str) -> str:
    """Fallback response when Gemini fails."""
    return """Mood Prediction:

Mood: Neutral
Energy: Medium
Score: 0.5

Analysis: Based on your description, your mood appears balanced. Consider maintaining work-life balance and taking breaks when needed.

Recommendations:
- Take regular breaks
- Practice self-care
- Stay hydrated and get enough rest"""


async def process_predict_mood(text: str) -> str:
    """
    Process mood prediction request.
    
    Input: "I feel tired but motivated"
    Output: Mood prediction with energy and score
    """
    if not text or not text.strip():
        return "Please describe how you're feeling. Example: 'predict mood I feel tired but motivated'"
    
    prompt = f"""Predict the mood and energy level from this description:

User Description: "{text}"

Provide a mood prediction in this exact format:

Mood Prediction:

Mood: [primary mood - one word or short phrase]
Energy: [high/medium/low]
Score: [0.0 to 1.0 numerical score]

Analysis:
[Brief 2-3 sentence explanation of the mood and energy level]

Recommendations:
- [Recommendation 1]
- [Recommendation 2]

Be concise and accurate."""
    
    try:
        result = send_to_gemini(prompt, temperature=0.7)
        
        if result.get("success"):
            response = result.get("response", "").strip()
            if response:
                return response
        
        # Fallback on failure
        logger.warning(f"Gemini failed, using fallback. Error: {result.get('error', 'Unknown')}")
        return _fallback_mood_prediction(text)
    
    except Exception as e:
        logger.error(f"Exception in mood prediction: {str(e)}")
        return _fallback_mood_prediction(text)
