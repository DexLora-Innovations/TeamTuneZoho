"""
Meeting summary processor
"""
from app.gemini_service import send_to_gemini
import logging

logger = logging.getLogger("WorkforceAIGhost.meeting_summary")


def _fallback_meeting_summary(text: str) -> str:
    """Fallback response when Gemini fails."""
    return """Meeting Notes:

Summary: Summary of the meeting discussion.

Key Points:
- Review the main topics discussed
- Note important decisions made
- Identify action items

Actions:
- Follow up on discussed items
- Complete assigned tasks

Decisions:
- Decisions made during the meeting

Timeline/Deadlines:
- Review mentioned deadlines

Follow-ups:
- Schedule follow-up if needed

Please provide more detailed meeting information for a comprehensive summary."""


async def process_meeting_summary(text: str) -> str:
    """
    Process meeting summary request.
    
    Input: "yesterday we discussed app UI, assigned tasks to Arun and Kavin, deadline Friday, and decision to move backend to cloud."
    Output: Structured meeting notes
    """
    if not text or not text.strip():
        return "Please provide meeting details to summarize. Example: 'meeting summary yesterday we discussed app UI, assigned tasks to Arun and Kavin, deadline Friday, and decision to move backend to cloud.'"
    
    prompt = f"""Create a structured meeting summary from the following information:

Meeting Information: "{text}"

Provide a comprehensive meeting summary in this exact format:

Meeting Notes:

Summary: [Brief 2-3 sentence summary of the meeting]

Key Points:
- [Key point 1]
- [Key point 2]
- [Key point 3]
- [Continue for all key points]

Actions:
- [Action item 1 with owner if mentioned]
- [Action item 2 with owner if mentioned]
- [Continue for all actions]

Decisions:
- [Decision 1]
- [Decision 2]
- [Continue for all decisions]

Timeline/Deadlines:
- [Any mentioned deadlines or timelines]

Follow-ups:
- [Any follow-up items or next steps]

Make the summary clear, organized, and actionable."""
    
    try:
        result = send_to_gemini(prompt, temperature=0.7)
        
        if result.get("success"):
            response = result.get("response", "").strip()
            if response:
                return response
        
        # Fallback on failure
        logger.warning(f"Gemini failed, using fallback. Error: {result.get('error', 'Unknown')}")
        return _fallback_meeting_summary(text)
    
    except Exception as e:
        logger.error(f"Exception in meeting summary: {str(e)}")
        return _fallback_meeting_summary(text)
