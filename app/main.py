"""
WorkforceAIGhost - Complete HR Bot Backend
FastAPI backend with full intent routing and HR AI features
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import logging
import json
import os
from typing import Optional, Dict, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import utilities
from app.utils.intents import detect_intent, get_help_menu
from app.utils.text import clean_text

# Import processors
from app.processors.task_breakdown import process_task_breakdown
from app.processors.meeting_summary import process_meeting_summary
from app.processors.predict_mood import process_predict_mood
from app.processors.hr_analysis import process_hr_analysis
from app.processors.analytics import (
    process_analytics_summary,
    process_trend,
    process_workload_check,
    process_relationship_check,
    process_wellness_index,
    process_coach,
    process_mood_week_report,
    process_productivity_tips
)

# Import generators
from app.hr_flows.generators import (
    generate_performance_review_prompt,
    generate_manager_report_prompt,
    generate_hr_explanation_prompt,
    generate_anonymous_feedback_prompt
)

from app.gemini_service import send_to_gemini

# Logging setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("WorkforceAIGhost")

# FastAPI app
app = FastAPI(
    title="WorkforceAIGhost",
    version="3.0.0",
    description="Complete HR AI Assistant with Gemini Integration"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CliqWebhookRequest(BaseModel):
    event_type: Optional[str] = None
    message: Optional[Dict[str, Any]] = None
    sender: Optional[Dict[str, Any]] = None
    user: Optional[Dict[str, Any]] = None
    text: Optional[str] = None
    channel: Optional[str] = None

class CliqWebhookResponse(BaseModel):
    text: str


# ---------------------------------------------------------------------
# 🔥 FIXED MESSAGE PROCESSOR — WORKS FOR ALL INTENTS
# ---------------------------------------------------------------------
async def process_message(intent: str, text: str, sender_name: str) -> str:
    try:
        cleaned = clean_text(text)

        if intent == "help_menu":
            return get_help_menu()

        elif intent == "task_breakdown":
            return await process_task_breakdown(cleaned)

        elif intent == "meeting_summary":
            return await process_meeting_summary(cleaned)

        elif intent == "predict_mood":
            return await process_predict_mood(cleaned)

        elif intent == "mood_week_report":
            return await process_mood_week_report()

        elif intent == "analytics_summary":
            return await process_analytics_summary()

        elif intent == "trend":
            return await process_trend()

        elif intent == "workload_check":
            return await process_workload_check(cleaned)

        elif intent == "relationship_check":
            return await process_relationship_check(cleaned)

        elif intent == "wellness_index":
            return await process_wellness_index()

        elif intent == "coach":
            return await process_coach()

        elif intent == "productivity_tips":
            return await process_productivity_tips()

        elif intent == "productivity_analysis":
            return await process_hr_analysis(cleaned, "productivity_analysis")

        elif intent == "conflict_check":
            return await process_hr_analysis(cleaned, "conflict_check")

        elif intent == "mood_analysis":
            return await process_hr_analysis(cleaned, "mood")

        elif intent == "burnout_analysis":
            return await process_hr_analysis(cleaned, "burnout")

        elif intent == "hr_analyze":
            return await process_hr_analysis(cleaned, "comprehensive")

        # DEFAULT → Comprehensive HR analysis
        return await process_hr_analysis(cleaned, "comprehensive")

    except Exception as e:
        logger.error(f"Message processing error: {e}", exc_info=True)
        return "I encountered an error while processing your request."


# ---------------------------------------------------------------------
# 🔥 FIXED CLEAN WEBHOOK — ACCEPTS ANY FORMAT, NEVER IGNORES REAL TEXT
# ---------------------------------------------------------------------
@app.post("/cliq/webhook")
async def cliq_webhook(request: Request):
    try:
        # Parse JSON
        try:
            body = await request.json()
        except:
            # Parse form fallback
            form = await request.form()
            body = {}
            for k, v in form.items():
                try:
                    body[k] = json.loads(v)
                except:
                    body[k] = v

        logger.info(f"📨 Parsed incoming payload: {body}")

        # -----------------------------------------------------------------
        # ✔ FIXED TEXT EXTRACTION (NO BUGS, NO WRONG OR-CHAIN)
        # -----------------------------------------------------------------
        text = ""

        # Text directly in root
        if "text" in body and body["text"]:
            text = str(body["text"]).strip()

        # Text inside message object
        elif "message" in body:
            msg = body["message"]
            if isinstance(msg, dict) and "text" in msg:
                text = str(msg["text"]).strip()
            else:
                text = str(msg).strip()

        # CLEAN HEARTBEAT FILTER — ONLY EMPTY STRINGS ARE IGNORED
        if text == "" or text == "{}":
            logger.info(f"⚠️ Ignoring heartbeat. Keys: {list(body.keys())}")
            return {"text": ""}

        # -----------------------------------------------------------------
        # ✔ EXTRACT SENDER NAME
        # -----------------------------------------------------------------
        sender = body.get("sender") or body.get("user") or {}
        sender_name = "User"

        if isinstance(sender, dict):
            sender_name = (
                sender.get("name")
                or sender.get("first_name")
                or sender.get("display_name")
                or "User"
            )
        else:
            sender_name = str(sender)

        logger.info(f"💬 Message from {sender_name}: {text}")

        # Detect intent
        intent, extracted_text = detect_intent(text)
        final_text = extracted_text if extracted_text else text

        logger.info(f"🎯 Intent detected: {intent}")

        # Process request
        response_text = await process_message(intent, final_text, sender_name)

        logger.info(f"✅ Response generated: {response_text[:200]}")

        return {"text": response_text}

    except Exception as e:
        logger.error(f"❌ Webhook error: {e}", exc_info=True)
        return {"text": "Bot error occurred."}


# ---------------------------------------------------------------------
# STARTUP EVENTS
# ---------------------------------------------------------------------
@app.on_event("startup")
async def startup_event():
    logger.info("🚀 WorkforceAIGhost starting...")
    logger.info(f"Gemini: {'Configured' if os.getenv('GEMINI_API_KEY') else 'Missing'}")
    logger.info("Startup complete.")


@app.on_event("shutdown")
async def shutdown_event():
    logger.info("🛑 WorkforceAIGhost shutting down...")
