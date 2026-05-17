"""
Refactored Main Entry Point - Onion Layered Architecture
===============================================================

Architecture Layers (from innermost to outermost):
1. Domain (core business logic)
   - entities.py: Business models
   - interfaces.py: Abstract contracts

2. Application (use cases)
   - use_cases.py: Business orchestration

3. Infrastructure (external services)
   - llm_provider.py: Groq API integration
   - translation_service.py: Translation business
   - word_service.py: Word generation business
   - prompts.py: LLM prompts

4. Presentation (API layer)
   - schemas.py: API request/response models
   - routes.py: API endpoints

5. Configuration
   - config.py: Dependency injection setup
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
import os
from dotenv import load_dotenv

load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# Import layered components
from infrastructure.llm_provider import GroqLLMProvider
from infrastructure.translation_service import ArabicTranslationService
from infrastructure.word_service import ArabicWordOfDayService
from application.use_cases import TranslateUseCase, GetWordOfDayUseCase, GetDialectsUseCase
from presentation.routes import create_routes
from presentation.schemas import TranslateRequestSchema

# ============================================
# DEPENDENCY INJECTION SETUP
# ============================================

# Infrastructure layer initialization
llm_provider = GroqLLMProvider()

# Services initialization
translation_service = ArabicTranslationService(llm_provider)
word_service = ArabicWordOfDayService(llm_provider)

# Use cases initialization
translate_use_case = TranslateUseCase(translation_service)
word_use_case = GetWordOfDayUseCase(word_service)
dialects_use_case = GetDialectsUseCase()

# ============================================
# FASTAPI APPLICATION SETUP
# ============================================

app = FastAPI(
    title="Arabic Dialect Translator API",
    description="Multi-layer architecture API for Arabic dialect translation and cultural education",
    version="2.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================
# ROUTES
# ============================================

@app.get("/", tags=["Health"])
async def root():
    """Health check endpoint"""
    return {
        "status": "running",
        "service": "Arabic Dialect Translator API",
        "version": "2.0.0",
        "architecture": "Onion Layered"
    }

# Include API routes with dependency injection
api_routes = create_routes(translate_use_case, word_use_case, dialects_use_case)
app.include_router(api_routes)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
