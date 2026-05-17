from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
from .models import TranslateRequest
from .handler import (
    handle_translate,
    handle_word_of_day,
    handle_get_dialects
)

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

app = FastAPI(title="Arabic Dialect Translator API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "running",
        "service": "Arabic Dialect Translator API",
        "version": "1.0.0"
    }

@app.post("/api/translate")
async def translate(request: TranslateRequest):
    """Translate English text to Arabic dialect"""
    return await handle_translate(request)

@app.get("/api/word-of-day")
async def word_of_day():
    """Generate a word of the day"""
    return await handle_word_of_day()

@app.get("/api/dialects")
async def get_dialects():
    """Get information about available dialects"""
    return await handle_get_dialects()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)