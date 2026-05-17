from pydantic import BaseModel

class TranslateRequest(BaseModel):
    text: str
    dialect: str

class TranslateResponse(BaseModel):
    dialect_arabic: str
    romanization: str
    standard_arabic: str
    tutor_notes: str

class WordOfDayResponse(BaseModel):
    word_arabic: str
    romanization: str
    english_meaning: str
    example_sentence: str
    fun_fact: str