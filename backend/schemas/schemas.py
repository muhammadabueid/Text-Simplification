from pydantic import BaseModel, Field, field_validator
from backend.config import MAX_CHARS

class TextIn(BaseModel):
    text: str = Field(..., description="English text")
    @field_validator("text")
    @classmethod
    def check(cls, v: str) -> str:
        v = v.strip()
        if not v: raise ValueError("Text must not be empty.")
        if len(v) > MAX_CHARS: raise ValueError(f"Text is too long (max {MAX_CHARS} characters).")
        return v

class Readability(BaseModel):
    characters: int; words: int; sentences: int
    avg_sentence_length: float; avg_word_length: float
    flesch_reading_ease: float; level: str

class SimplifyOut(BaseModel):
    original: str; simplified: str
    original_readability: Readability; simplified_readability: Readability
    model: str; latency_ms: int

class AnalyzeOut(BaseModel):
    readability: Readability
