from fastapi import HTTPException
from datetime import datetime
import logging
from .models import TranslateRequest, TranslateResponse
from .prompt import DIALECT_PROMPTS, WORD_OF_DAY_PROMPT
from .utils import call_groq, validate_dialect, validate_text

logger = logging.getLogger(__name__)

async def handle_translate(request: TranslateRequest):
    """Handle translation requests."""
    if not validate_text(request.text):
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    if not validate_dialect(request.dialect):
        raise HTTPException(
            status_code=400,
            detail="Invalid dialect. Must be one of: hijazi, najdi, gulf"
        )
    
    try:
        system_prompt = DIALECT_PROMPTS[request.dialect]
        user_message = f"Translate this English phrase to {request.dialect} Arabic: '{request.text}'"
        
        result = call_groq(system_prompt, user_message)
        
        return {
            "result": result,
            "timestamp": datetime.now().isoformat()
        }
    
    except Exception as e:
        logger.error(f"Translation error: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Translation failed: {str(e)}"
        )

async def handle_word_of_day():
    """Handle word of day requests."""
    try:
        user_message = "Generate a word of the day from Arabic culture."
        result = call_groq(WORD_OF_DAY_PROMPT, user_message)
        
        if isinstance(result, dict):
            result["generated_at"] = datetime.now().isoformat()
        return result
    
    except Exception as e:
        logger.error(f"Word of day error: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Word of day generation failed: {str(e)}"
        )

async def handle_get_dialects():
    """Handle dialect information requests."""
    return {
        "hijazi": {
            "name": "Hijazi Arabic",
            "region": "Western Saudi Arabia (Jeddah, Mecca, Medina)",
            "flag": "🇸🇦",
            "speakers": "~3 million",
            "characteristics": ["Influenced by trade routes", "Musical intonation", "Unique vowel system"]
        },
        "najdi": {
            "name": "Najdi Arabic",
            "region": "Central Saudi Arabia (Riyadh)",
            "flag": "🇸🇦",
            "speakers": "~5 million",
            "characteristics": ["Most conservative", "Emphatic consonants", "Formality in speech"]
        },
        "gulf": {
            "name": "Gulf Arabic",
            "region": "UAE, Kuwait, Bahrain, Qatar, Saudi Gulf Coast",
            "flag": "🌊",
            "speakers": "~8 million",
            "characteristics": ["Persian influences", "English borrowings", "Musical rhythm"]
        }
    }