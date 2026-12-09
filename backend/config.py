import os
from pathlib import Path
from dotenv import load_dotenv
ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")
model_dir_value = os.getenv("MODEL_DIR", "backend/models/simplifier")
MODEL_DIR = Path(model_dir_value)
if not MODEL_DIR.is_absolute():
    MODEL_DIR = (ROOT / MODEL_DIR).resolve()
ALLOW_BASELINE = os.getenv("ALLOW_BASELINE_MODEL", "false").lower() == "true"
BASELINE_MODEL = os.getenv("BASELINE_MODEL", "google/flan-t5-base")
MAX_CHARS = int(os.getenv("MAX_INPUT_CHARS", "5000"))
CORS_ORIGINS = [o.strip() for o in os.getenv("CORS_ORIGINS", "*").split(",")]
FRONTEND_DIR = ROOT / "frontend"
