"""
Message logging models
"""
from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field


class MessageLog(BaseModel):
    """Message log model for MongoDB"""
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    sender_name: str
    message_text: str
    response_text: Optional[str] = None
    intent: Optional[str] = None
    language_detected: Optional[str] = None
    mood_score: Optional[float] = None
    burnout_risk: Optional[str] = None
    stress_level: Optional[str] = None
    conflict_risk: Optional[str] = None
    productivity_score: Optional[float] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)
    processing_time_ms: Optional[float] = None
    error: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "timestamp": "2024-01-15T10:30:00Z",
                "sender_name": "John Doe",
                "message_text": "I'm feeling very stressed about the upcoming deadline",
                "response_text": "I understand your concern...",
                "intent": "general_chat",
                "language_detected": "english",
                "mood_score": -0.3,
                "burnout_risk": "medium",
                "stress_level": "high",
                "conflict_risk": "low",
                "productivity_score": 0.65,
                "metadata": {},
                "processing_time_ms": 1250.5
            }
        }


def message_log_to_dict(log: MessageLog) -> Dict[str, Any]:
    """Convert MessageLog to dictionary for MongoDB."""
    return {
        "timestamp": log.timestamp,
        "sender_name": log.sender_name,
        "message_text": log.message_text,
        "response_text": log.response_text,
        "intent": log.intent,
        "language_detected": log.language_detected,
        "mood_score": log.mood_score,
        "burnout_risk": log.burnout_risk,
        "stress_level": log.stress_level,
        "conflict_risk": log.conflict_risk,
        "productivity_score": log.productivity_score,
        "metadata": log.metadata,
        "processing_time_ms": log.processing_time_ms,
        "error": log.error
    }





