"""Real-model smoke test. Skipped unless a model is available (fine-tuned dir or ALLOW_BASELINE_MODEL=true)."""
import pytest
from backend.services.simplifier import SimplifierService

def test_real_inference():
    s = SimplifierService(); s.load()
    if not s.is_loaded: pytest.skip(str(s.error))
    out = s.simplify("The implementation of innovative methodologies facilitates substantial improvements.")
    assert isinstance(out, str) and out.strip()
