"""Evaluate a seq2seq simplifier on the held-out test split."""
import argparse, json
import pandas as pd, torch, evaluate
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
from backend.services.readability import analyze

def main(a):
    df = pd.read_csv(f"{a.data}/test.csv").dropna()
    if a.limit: df = df.head(a.limit)
    tok = AutoTokenizer.from_pretrained(a.model); m = AutoModelForSeq2SeqLM.from_pretrained(a.model).eval()
    dev = "cuda" if torch.cuda.is_available() else "cpu"; m.to(dev)
    src, preds = df.source.tolist(), []
    for i in range(0, len(src), a.batch):
        enc = tok(["simplify: " + s for s in src[i:i+a.batch]], return_tensors="pt", padding=True, truncation=True, max_length=128).to(dev)
        with torch.no_grad(): out = m.generate(**enc, max_new_tokens=128, num_beams=4, no_repeat_ngram_size=3)
        preds += tok.batch_decode(out, skip_special_tokens=True)
    refs = df.target.tolist()
    source_read = [analyze(s)["flesch_reading_ease"] for s in src]
    pred_read = [analyze(p)["flesch_reading_ease"] for p in preds]
    source_words = [analyze(s)["words"] for s in src]
    pred_words = [analyze(p)["words"] for p in preds]
    res = {"model": a.model, "n": len(df),
           "SARI": evaluate.load("sari").compute(sources=src, predictions=preds, references=[[r] for r in refs])["sari"],
           "BLEU": evaluate.load("sacrebleu").compute(predictions=preds, references=[refs])["score"],
           **evaluate.load("rouge").compute(predictions=preds, references=refs),
           "flesch_source": round(sum(source_read) / len(source_read), 2),
           "flesch_pred": round(sum(pred_read) / len(pred_read), 2),
           "mean_sentence_length_source": round(sum(source_words) / len(source_words), 2),
           "mean_sentence_length_pred": round(sum(pred_words) / len(pred_words), 2),
           "mean_word_reduction_ratio": round(sum(max(0, sw-pw)/max(sw, 1) for sw,pw in zip(source_words,pred_words))/len(df), 4),
           "examples": [{"original": s, "reference": r, "prediction": p} for s,r,p in list(zip(src,refs,preds))[:20]]}
    if a.bertscore:
        f = evaluate.load("bertscore").compute(predictions=preds, references=refs, lang="en")["f1"]; res["BERTScore_F1"] = sum(f) / len(f)
    tag = a.model.replace("/", "_").replace("\\", "_").replace(":", "")
    import os
    os.makedirs("reports", exist_ok=True)
    with open(f"reports/eval_{tag}.json", "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)
    with open("reports/model_evaluation.json", "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)
    pd.DataFrame({"source": src, "prediction": preds, "reference": refs}).head(50).to_csv(
        f"reports/samples_{tag}.csv", index=False
    )
    print(json.dumps(res, indent=2))

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--model", required=True); p.add_argument("--data", default="ai/data/processed")
    p.add_argument("--limit", type=int, default=0); p.add_argument("--batch", type=int, default=16)
    p.add_argument("--bertscore", action="store_true"); main(p.parse_args())
