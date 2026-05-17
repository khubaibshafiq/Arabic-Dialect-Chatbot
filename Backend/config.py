"""Application configuration and dependency injection."""
import logging
from dotenv import load_dotenv
from .infrastructure.llm_provider import GroqLLMProvider
from .infrastructure.translation_service import ArabicTranslationService
from .infrastructure.word_service import ArabicWordOfDayService
from .application.use_cases import TranslateUseCase, GetWordOfDayUseCase, GetDialectsUseCase

load_dotenv()

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)


def get_dependencies():
    """Create and return all application dependencies (dependency injection)."""
    
    # Infrastructure layer
    llm_provider = GroqLLMProvider()
    
    # Services
    translation_service = ArabicTranslationService(llm_provider)
    word_service = ArabicWordOfDayService(llm_provider)
    
    # Use cases
    translate_use_case = TranslateUseCase(translation_service)
    word_use_case = GetWordOfDayUseCase(word_service)
    dialects_use_case = GetDialectsUseCase()
    
    return {
        "translate_use_case": translate_use_case,
        "word_use_case": word_use_case,
        "dialects_use_case": dialects_use_case
    }
