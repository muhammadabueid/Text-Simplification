"""Run: pytest -q.  API tests inject a FAKE engine to test the HTTP contract only;
they say nothing about model quality. Real inference lives in test_model_real.py."""
import os
import pandas as pd, pytest
from fastapi.testclient import TestClient
from ai.preprocessing.prepare_data import detokenize, MOJIBAKE, bucket
from backend.main import app
from backend.services.readability import analyze
from backend.services.simplifier import SimplifierService, get_service

class FakeEngine(SimplifierService):
    def __init__(self, loaded=True):
        super().__init__(); self.model = object() if loaded else None; self.name = "fake-test-engine"
    def simplify(self, text): return text.lower()

def client(loaded=True):
    app.dependency_overrides[get_service] = lambda: FakeEngine(loaded)
    return TestClient(app)  # no `with`: skips real model loading

def test_detokenize():
    assert detokenize("Mani 's Psalms ( of Thomas ) do n't , ok .") == "Mani's Psalms (of Thomas) don't, ok."

def test_mojibake_detected():
    assert MOJIBAKE.search("AmbÃ rieux") and MOJIBAKE.search("1809 â '' 11") and not MOJIBAKE.search("Säve-Söderberg")

def test_bucket_deterministic():
    assert bucket("Same Source") == bucket("same source")

def test_readability_orders_difficulty():
    easy = analyze("The cat sat on the mat. It was happy.")
    hard = analyze("The implementation of innovative methodologies facilitates substantial improvements.")
    assert easy["flesch_reading_ease"] > hard["flesch_reading_ease"]

def test_health_and_info():
    c = client(); assert c.get("/health").json()["model_loaded"] is True
    assert c.get("/api/model-info").json()["name"] == "fake-test-engine"

def test_simplify_ok_and_multiple_requests():
    c = client()
    for i in range(5):
        r = c.post("/api/simplify", json={"text": f"Hello World {i}."}); assert r.status_code == 200
        assert r.json()["simplified"] == f"hello world {i}."
    assert {"original_readability", "simplified_readability", "latency_ms"} <= r.json().keys()

def test_empty_missing_and_long_input():
    c = client()
    assert c.post("/api/simplify", json={"text": "   "}).status_code == 422
    assert c.post("/api/simplify", json={}).status_code == 422
    r = c.post("/api/simplify", json={"text": "a" * 5001})
    assert r.status_code == 422 and "too long" in r.json()["detail"]

def test_model_unavailable_gives_503():
    assert client(loaded=False).post("/api/simplify", json={"text": "Hi."}).status_code == 503

def test_analyze_endpoint():
    assert client().post("/api/analyze", json={"text": "One two three."}).json()["readability"]["words"] == 3

def test_processed_splits_have_no_source_overlap():
    if not os.path.exists("ai/data/processed/train.csv"): pytest.skip("run prepare_data.py first")
    splits = [pd.read_csv(f"ai/data/processed/{name}.csv") for name in ("train", "validation", "test")]
    normalized = [set(frame.source.fillna("").str.lower().str.strip()) for frame in splits]
    assert not (normalized[0] & normalized[1])
    assert not (normalized[0] & normalized[2])
    assert not (normalized[1] & normalized[2])
