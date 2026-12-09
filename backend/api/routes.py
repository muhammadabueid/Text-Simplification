import logging, time
from fastapi import APIRouter, Depends, HTTPException
from backend.schemas.schemas import AnalyzeOut, SimplifyOut, TextIn
from backend.services.readability import analyze
from backend.services.simplifier import SimplifierService, get_service

log = logging.getLogger("api")
router = APIRouter()

@router.get("/health")
def health(svc: SimplifierService = Depends(get_service)):
    return {"status": "ok" if svc.is_loaded else "degraded", "model_loaded": svc.is_loaded, "detail": svc.error}

@router.get("/api/model-info")
def model_info(svc: SimplifierService = Depends(get_service)):
    return svc.info()

@router.post("/api/analyze", response_model=AnalyzeOut)
def analyze_text(body: TextIn):
    return {"readability": analyze(body.text)}

@router.post("/api/simplify", response_model=SimplifyOut)
def simplify(body: TextIn, svc: SimplifierService = Depends(get_service)):
    if not svc.is_loaded:
        raise HTTPException(503, svc.error or "Model is not loaded.")
    t0 = time.perf_counter()
    try:
        result = svc.simplify(body.text)
    except Exception:
        log.exception("Inference failed")
        raise HTTPException(500, "The model failed to process this text.")
    ms = int((time.perf_counter() - t0) * 1000)
    log.info("simplified %d chars in %d ms", len(body.text), ms)
    return {"original": body.text, "simplified": result, "original_readability": analyze(body.text),
            "simplified_readability": analyze(result), "model": svc.name, "latency_ms": ms}
