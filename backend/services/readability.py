import re

def _syllables(w: str) -> int:
    w = re.sub(r"[^a-z]", "", w.lower())
    if not w: return 0
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith("le") and n > 1: n -= 1
    return max(n, 1)

def split_sentences(text: str) -> list[str]:
    return [s for s in re.split(r"(?<=[.!?])\s+|\n+", text.strip()) if s.strip()]

def analyze(text: str) -> dict:
    words = re.findall(r"[A-Za-z0-9'’-]+", text)
    sents = split_sentences(text)
    if not words:
        return {"characters": len(text), "words": 0, "sentences": 0, "avg_sentence_length": 0.0,
                "avg_word_length": 0.0, "flesch_reading_ease": 0.0, "level": "n/a"}
    wps = len(words) / max(len(sents), 1)
    syl = sum(_syllables(w) for w in words) / len(words)
    fre = round(206.835 - 1.015 * wps - 84.6 * syl, 1)
    level = ("very easy" if fre >= 80 else "easy" if fre >= 60 else "fairly difficult" if fre >= 50
             else "difficult" if fre >= 30 else "very difficult")
    return {"characters": len(text), "words": len(words), "sentences": len(sents),
            "avg_sentence_length": round(wps, 1), "avg_word_length": round(sum(map(len, words)) / len(words), 2),
            "flesch_reading_ease": fre, "level": level}
