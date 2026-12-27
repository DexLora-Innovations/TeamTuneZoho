"""
Task breakdown processor
"""
from app.gemini_service import send_to_gemini
import logging

logger = logging.getLogger("WorkforceAIGhost.task_breakdown")


def _fallback_task_breakdown(text: str) -> str:
    """Fallback response when Gemini fails."""
    return """Task Breakdown:

Based on your input, here are the key tasks:

Task 1: Please review and organize the tasks mentioned
Task 2: Prioritize based on urgency and importance
Task 3: Allocate time for each task

Timeline:
- When to start: As soon as possible
- When to complete: Review deadlines
- Estimated duration: Based on task complexity

Priority Suggestions:
- High Priority: Critical and urgent tasks
- Medium Priority: Important but not urgent tasks
- Low Priority: Tasks that can be deferred

Please provide more details for a customized breakdown."""


async def process_task_breakdown(text: str) -> str:
    """
    Process task breakdown request.
    
    Input: "tomorrow I have 4 works website fix, testing, documentation, review"
    Output: Structured task breakdown with timeline and priorities
    """
    if not text or not text.strip():
        return "Please provide the tasks you want me to break down. Example: 'task breakdown tomorrow I have 4 works website fix, testing, documentation, review'"
    
    prompt = f"""Break down the following tasks into a structured format:

Task Input: "{text}"

Provide a detailed task breakdown in this exact format:

Task Breakdown:
- Task 1: [detailed description]
- Task 2: [detailed description]
- Task 3: [detailed description]
- [Continue for all tasks]

Timeline:
- When to start: [specific time/date]
- When to complete: [specific time/date or duration]
- Estimated duration: [time estimate]

Priority Suggestions:
- High Priority: [list high priority tasks]
- Medium Priority: [list medium priority tasks]
- Low Priority: [list low priority tasks]

Additional Recommendations:
[Provide any helpful suggestions]

Make sure the breakdown is actionable and clear."""
    
    try:
        result = send_to_gemini(prompt, temperature=0.7)
        
        if result.get("success"):
            response = result.get("response", "").strip()
            if response:
                return response
        
        # Fallback on failure
        logger.warning(f"Gemini failed, using fallback. Error: {result.get('error', 'Unknown')}")
        return _fallback_task_breakdown(text)
    
    except Exception as e:
        logger.error(f"Exception in task breakdown: {str(e)}")
        return _fallback_task_breakdown(text)
