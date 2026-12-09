"""Fine-tune FLAN-T5 for text simplification."""
import argparse, json
from pathlib import Path
import torch
from datasets import load_dataset
from transformers import (AutoModelForSeq2SeqLM, AutoTokenizer, DataCollatorForSeq2Seq,
                          Seq2SeqTrainer, Seq2SeqTrainingArguments)
from transformers.trainer_callback import EarlyStoppingCallback

def main(a):
    torch.manual_seed(a.seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(a.seed)
    tok = AutoTokenizer.from_pretrained(a.model)
    model = AutoModelForSeq2SeqLM.from_pretrained(a.model)
    ds = load_dataset("csv", data_files={
        "train": str(Path(a.data) / "train.csv"),
        "validation": str(Path(a.data) / "validation.csv"),
    })
    if a.max_train_samples:
        ds["train"] = ds["train"].shuffle(seed=a.seed).select(range(min(a.max_train_samples, len(ds["train"]))))
    if len(ds["validation"]) == 0:
        raise ValueError("Validation split is empty.")

    def prep(b):
        x = tok(["simplify: " + s for s in b["source"]], max_length=128, truncation=True)
        x["labels"] = tok(text_target=b["target"], max_length=128, truncation=True)["input_ids"]
        return x

    ds = ds.map(prep, batched=True, remove_columns=["source", "target"])
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out + "_ckpt").mkdir(parents=True, exist_ok=True)
    args = Seq2SeqTrainingArguments(
        output_dir=a.out + "_ckpt", num_train_epochs=a.epochs, learning_rate=a.lr,
        per_device_train_batch_size=a.batch, per_device_eval_batch_size=a.batch,
        gradient_accumulation_steps=a.grad_accum,
        eval_strategy="epoch", save_strategy="epoch", save_total_limit=2,
        load_best_model_at_end=True, metric_for_best_model="eval_loss", greater_is_better=False,
        logging_steps=100, fp16=torch.cuda.is_available(), bf16=False,
        seed=a.seed, report_to="none",
    )
    callbacks = [EarlyStoppingCallback(early_stopping_patience=a.patience)]
    tr = Seq2SeqTrainer(model=model, args=args, train_dataset=ds["train"], eval_dataset=ds["validation"],
                        data_collator=DataCollatorForSeq2Seq(tok, model=model),
                        callbacks=callbacks)
    tr.train(resume_from_checkpoint=a.resume if a.resume else None)
    model.generation_config.max_new_tokens = 128
    model.generation_config.num_beams = 4
    model.generation_config.no_repeat_ngram_size = 3
    model.generation_config.early_stopping = True
    tr.save_model(a.out); tok.save_pretrained(a.out)
    Path("reports").mkdir(parents=True, exist_ok=True)
    Path("reports/training_log.json").write_text(json.dumps(tr.state.log_history, indent=2), encoding="utf-8")
    Path(a.out, "model_metadata.json").write_text(json.dumps({
        "base_model": a.model,
        "task": "text-simplification",
        "task_prefix": "simplify: ",
        "seed": a.seed,
        "epochs": a.epochs,
        "learning_rate": a.lr,
        "batch_size": a.batch,
        "gradient_accumulation_steps": a.grad_accum,
        "max_input_tokens": 128,
        "max_new_tokens": 128,
    }, indent=2), encoding="utf-8")
    print("Saved to", a.out)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="google/flan-t5-small")
    p.add_argument("--data", default="ai/data/processed")
    p.add_argument("--out", default="backend/models/simplifier")
    p.add_argument("--epochs", type=float, default=1)
    p.add_argument("--lr", type=float, default=3e-4)
    p.add_argument("--batch", type=int, default=8)
    p.add_argument("--grad_accum", type=int, default=1)
    p.add_argument("--max_train_samples", type=int, default=0)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--patience", type=int, default=2)
    p.add_argument("--resume", type=str, default="")
    main(p.parse_args())
