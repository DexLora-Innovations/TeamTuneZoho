from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="WorkforceAIGhost", version="3.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class CliqWebhookRequest(BaseModel):
    event_type: str
    message: dict
    sender: dict
    channel: str

class CliqWebhookResponse(BaseModel):
    text: str

# Existing endpoints
@app.get("/")
async def root():
    return {"app": "WorkforceAIGhost", "version": "3.0.0", "status": "running"}

@app.get("/health")
async def health():
    return {"health": "ok"}

@app.get("/ping")
async def ping():
    return {"ok": True}

# NEW Cliq webhook endpoint
@app.post("/cliq/webhook", response_model=CliqWebhookResponse)
async def cliq_webhook(request: CliqWebhookRequest):
    try:
        message_text = request.message.get("text", "")
        sender_name = request.sender.get("name", "Unknown")
        
        logger.info(f"Received message from {sender_name}: {message_text}")
        
        # Bot logic
        if "hello" in message_text.lower():
            response_text = f"Hello {sender_name}! How can I help you?"
        else:
            response_text = f"You said: {message_text}"
        
        return {"text": response_text}
        
    except Exception as e:
        logger.error(f"Error processing webhook: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)