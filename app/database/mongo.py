"""
MongoDB database integration using pymongo
"""
import os
import logging
from typing import Optional, Dict, Any
from datetime import datetime
from pymongo import MongoClient
from pymongo.collection import Collection
from pymongo.database import Database
from pymongo.errors import ConnectionFailure, OperationFailure

logger = logging.getLogger("WorkforceAIGhost.mongo")

# Global MongoDB connection
_mongo_client: Optional[MongoClient] = None
_mongo_db: Optional[Database] = None


def get_mongo_client() -> Optional[MongoClient]:
    """Get or create MongoDB client."""
    global _mongo_client
    
    if _mongo_client is not None:
        return _mongo_client
    
    mongo_url = os.getenv("MONGO_URL")
    if not mongo_url:
        logger.warning("MONGO_URL not set, MongoDB logging disabled")
        return None
    
    try:
        _mongo_client = MongoClient(
            mongo_url,
            serverSelectionTimeoutMS=5000,
            connectTimeoutMS=5000,
            socketTimeoutMS=5000
        )
        # Test connection
        _mongo_client.admin.command('ping')
        logger.info("✅ MongoDB connection established")
        return _mongo_client
    except ConnectionFailure as e:
        logger.error(f"❌ MongoDB connection failed: {e}")
        _mongo_client = None
        return None
    except Exception as e:
        logger.error(f"❌ MongoDB initialization error: {e}")
        _mongo_client = None
        return None


def get_database() -> Optional[Database]:
    """Get MongoDB database instance."""
    global _mongo_db
    
    client = get_mongo_client()
    if client is None:
        return None
    
    if _mongo_db is None:
        db_name = os.getenv("MONGO_DB_NAME", "workforceaighost")
        _mongo_db = client[db_name]
        logger.info(f"Using MongoDB database: {db_name}")
    
    return _mongo_db


def get_message_logs_collection() -> Optional[Collection]:
    """Get message logs collection."""
    db = get_database()
    if db is None:
        return None
    return db.message_logs


def _log_message_sync(
    sender_name: str,
    message_text: str,
    response_text: Optional[str] = None,
    intent: Optional[str] = None,
    language_detected: Optional[str] = None,
    mood_score: Optional[float] = None,
    burnout_risk: Optional[str] = None,
    stress_level: Optional[str] = None,
    conflict_risk: Optional[str] = None,
    productivity_score: Optional[float] = None,
    metadata: Optional[Dict[str, Any]] = None,
    processing_time_ms: Optional[float] = None,
    error: Optional[str] = None
) -> bool:
    """Synchronous logging function."""
    collection = get_message_logs_collection()
    if collection is None:
        return False
    
    try:
        log_entry = {
            "timestamp": datetime.utcnow(),
            "sender_name": sender_name,
            "message_text": message_text,
            "response_text": response_text,
            "intent": intent,
            "language_detected": language_detected,
            "mood_score": mood_score,
            "burnout_risk": burnout_risk,
            "stress_level": stress_level,
            "conflict_risk": conflict_risk,
            "productivity_score": productivity_score,
            "metadata": metadata or {},
            "processing_time_ms": processing_time_ms,
            "error": error
        }
        
        collection.insert_one(log_entry)
        logger.debug(f"✅ Message logged to MongoDB for {sender_name}")
        return True
    except Exception as e:
        logger.error(f"❌ Failed to log message to MongoDB: {e}")
        return False


async def log_message(
    sender_name: str,
    message_text: str,
    response_text: Optional[str] = None,
    intent: Optional[str] = None,
    language_detected: Optional[str] = None,
    mood_score: Optional[float] = None,
    burnout_risk: Optional[str] = None,
    stress_level: Optional[str] = None,
    conflict_risk: Optional[str] = None,
    productivity_score: Optional[float] = None,
    metadata: Optional[Dict[str, Any]] = None,
    processing_time_ms: Optional[float] = None,
    error: Optional[str] = None
) -> bool:
    """
    Log message to MongoDB (non-blocking async wrapper).
    Runs sync pymongo operation in thread pool to avoid blocking.
    """
    import asyncio
    
    try:
        # Run sync function in thread pool
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(
            None,
            _log_message_sync,
            sender_name,
            message_text,
            response_text,
            intent,
            language_detected,
            mood_score,
            burnout_risk,
            stress_level,
            conflict_risk,
            productivity_score,
            metadata,
            processing_time_ms,
            error
        )
        return result
    except Exception as e:
        logger.error(f"Error in async log_message: {e}")
        return False


def close_mongo_connection():
    """Close MongoDB connection."""
    global _mongo_client, _mongo_db
    
    if _mongo_client:
        try:
            _mongo_client.close()
            logger.info("MongoDB connection closed")
        except Exception as e:
            logger.error(f"Error closing MongoDB connection: {e}")
    
    _mongo_client = None
    _mongo_db = None

