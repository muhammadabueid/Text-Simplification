
"""Loads the seq2seq model ONCE and serves simplification requests."""

import logging
import re
import threading

from backend import config
from backend.services.readability import split_sentences

log = logging.getLogger("simplifier")


class SimplifierService:
    def __init__(self):
        self.model = None
        self.tokenizer = None
        self.name = "not loaded"
        self.kind = "none"
        self.error = None
        self.device = None
        self._lock = threading.Lock()

    @property
    def is_loaded(self) -> bool:
        return self.model is not None

    def load(self):
        try:
            import torch
            from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

            self.model = None
            self.tokenizer = None
            self.error = None

            if (config.MODEL_DIR / "config.json").exists():
                src = str(config.MODEL_DIR)
                self.kind = "fine-tuned"

            elif config.ALLOW_BASELINE:
                src = config.BASELINE_MODEL
                self.kind = "baseline (NOT fine-tuned)"

            else:
                self.error = (
                    f"No model found at {config.MODEL_DIR}. "
                    "Train one (ai/training/train.py) or "
                    "set ALLOW_BASELINE_MODEL=true."
                )
                log.warning(self.error)
                return

            self.tokenizer = AutoTokenizer.from_pretrained(src)

            self.model = AutoModelForSeq2SeqLM.from_pretrained(src).eval()

            self.device = "cuda" if torch.cuda.is_available() else "cpu"
            self.model.to(self.device)

            self.name = src

            log.info(
                "Loaded %s model from %s on %s",
                self.kind,
                src,
                self.device
            )

        except Exception as e:
            self.model = None
            self.error = f"{type(e).__name__}: {e}"
            log.exception("Model load failed")

    def info(self) -> dict:
        return {
            "loaded": self.is_loaded,
            "name": self.name,
            "kind": self.kind,
            "error": self.error,
            "device": self.device,
            "max_input_chars": config.MAX_CHARS,
            "task_prefix": "simplify: "
        }

    def simplify(self, text: str) -> str:
        if not self.is_loaded:
            raise RuntimeError("Model is not loaded.")

        import torch

        sents = split_sentences(text) or [text]
        out = []

        with self._lock, torch.no_grad():

            for i in range(0, len(sents), 8):

                batch = sents[i:i + 8]

                # Match the input format used during model training.
                enc = self.tokenizer(
                    ["simplify: " + sentence for sentence in batch],
                    return_tensors="pt",
                    padding=True,
                    truncation=True,
                    max_length=128
                ).to(self.device)

                # Match the generation settings used during evaluation.
                gen = self.model.generate(
                    **enc,
                    max_new_tokens=128,
                    num_beams=4,
                    no_repeat_ngram_size=3
                )

                out += [
                    re.sub(
                        r"^(?:simplify:\s*)+",
                        "",
                        sentence.strip(),
                        flags=re.IGNORECASE
                    )
                    for sentence in self.tokenizer.batch_decode(
                        gen,
                        skip_special_tokens=True
                    )
                ]

        return " ".join(sentence.strip() for sentence in out)


service = SimplifierService()


def get_service() -> SimplifierService:
    return service
