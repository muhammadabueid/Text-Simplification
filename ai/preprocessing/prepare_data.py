"""Prepare the local WikiLarge Excel dataset into leakage-safe split CSVs."""
import argparse
import hashlib
import json
import re
from pathlib import Path

import pandas as pd

MOJIBAKE = re.compile(r"[ÃÂ]|â\s*['\"`]")  # lost UTF-8/Latin-1 byte damage


def detokenize(text: str) -> str:
    """Undo PTB-style tokenisation while preserving sentence meaning."""
    text = re.sub(r"\s+", " ", str(text)).strip()
    text = re.sub(r"\b(\w+)\s+n't\b", r"\1n't", text)
    text = re.sub(r"\s+('s|'re|'ve|'ll|'d|'m)\b", r"\1", text)
    text = re.sub(r"\s+([,.;:!?%)\]])", r"\1", text)
    text = re.sub(r"([(\[])\s+", r"\1", text)
    return text.replace(" -- ", " – ")


def normalized_key(text: str) -> str:
    return re.sub(r"\s+", " ", str(text).lower()).strip()


def bucket(key: str, seed: int = 42) -> int:
    digest = hashlib.sha256(f"{seed}|{normalized_key(key)}".encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "big") % 1000


def find_dataset_sheet(book: pd.ExcelFile) -> str:
    for sheet in book.sheet_names:
        frame = pd.read_excel(book, sheet_name=sheet)
        cols = {re.sub(r"[^a-z0-9]+", "", str(c).lower()): c for c in frame.columns}
        if any("original" in c or "source" in c for c in cols) and any(
            "simplified" in c or "target" in c for c in cols
        ):
            return sheet
    raise ValueError("Could not find source/target columns in the Excel workbook.")


def main(xlsx: str, out: str, report: str, seed: int = 42) -> dict:
    xlsx = Path(xlsx)
    book = pd.ExcelFile(xlsx)
    sheet = find_dataset_sheet(book)
    raw = pd.read_excel(book, sheet_name=sheet)
    cols = list(raw.columns)
    source_col = next(
        c for c in cols
        if any(token in re.sub(r"[^a-z0-9]+", "", str(c).lower()) for token in ("original", "source"))
    )
    target_col = next(
        c for c in cols
        if any(token in re.sub(r"[^a-z0-9]+", "", str(c).lower()) for token in ("simplified", "target"))
    )
    df = raw[[source_col, target_col]].rename(columns={source_col: "source", target_col: "target"})

    stats = {
        "dataset": str(xlsx),
        "sheet": sheet,
        "source_column": source_col,
        "target_column": target_col,
        "seed": seed,
        "original_rows": int(len(df)),
        "missing_source": int(df.source.isna().sum()),
        "missing_target": int(df.target.isna().sum()),
    }

    df = df.dropna(subset=["source", "target"]).copy()
    stats["dropped_missing"] = int(len(raw) - len(df))
    df = df.assign(source=df.source.map(detokenize), target=df.target.map(detokenize))
    bad = df.source.str.contains(MOJIBAKE, regex=True, na=False) | df.target.str.contains(MOJIBAKE, regex=True, na=False)
    stats["dropped_mojibake"] = int(bad.sum())
    df = df.loc[~bad].copy()

    df["source_key"] = df.source.map(normalized_key)
    df["target_key"] = df.target.map(normalized_key)
    df = df.loc[df.source_key.ne("") & df.target_key.ne("") & df.source_key.ne(df.target_key)].copy()
    stats["dropped_empty_or_identical"] = int(len(raw) - stats["dropped_missing"] - stats["dropped_mojibake"] - len(df))

    stats["duplicate_source_target_pairs"] = int(df.duplicated(["source_key", "target_key"]).sum())
    df = df.drop_duplicates(["source_key", "target_key"])
    group_targets = df.groupby("source_key", sort=False)["target_key"].nunique()
    conflicting_sources = set(group_targets[group_targets > 1].index)
    stats["conflicting_source_groups"] = int(len(conflicting_sources))
    stats["dropped_conflicting_source_records"] = int(df.source_key.isin(conflicting_sources).sum())
    df = df.loc[~df.source_key.isin(conflicting_sources)].copy()

    df["split"] = df.source_key.map(
        lambda key: "test" if bucket(key, seed) < 100
        else "validation" if bucket(key, seed) < 200
        else "train"
    )

    tr_targets = set(df.loc[df.split == "train", "target_key"])
    target_leak = df.split.ne("train") & df.target_key.isin(tr_targets)
    stats["dropped_target_overlap_records"] = int(target_leak.sum())
    df = df.loc[~target_leak].copy()

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for split in ("train", "validation", "test"):
        df.loc[df.split == split, ["source", "target"]].to_csv(out / f"{split}.csv", index=False)

    splits = df.split.value_counts().to_dict()
    overlap_val = len(set(df.loc[df.split == "train", "source_key"]) & set(df.loc[df.split == "validation", "source_key"]))
    overlap_test = len(set(df.loc[df.split == "train", "source_key"]) & set(df.loc[df.split == "test", "source_key"]))
    overlap_val_test = len(set(df.loc[df.split == "validation", "source_key"]) & set(df.loc[df.split == "test", "source_key"]))
    stats.update({
        "valid_records": int(len(df)),
        "removed_records": int(len(raw) - len(df)),
        "duplicate_source_groups": int(df.source_key.duplicated(keep=False).sum()),
        "final_training_size": int(splits.get("train", 0)),
        "final_validation_size": int(splits.get("validation", 0)),
        "final_test_size": int(splits.get("test", 0)),
        "splits": splits,
        "words_source_mean": round(float(df.source.str.split().str.len().mean()), 2),
        "words_target_mean": round(float(df.target.str.split().str.len().mean()), 2),
        "source_overlap_train_val": overlap_val,
        "source_overlap_train_test": overlap_test,
        "source_overlap_validation_test": overlap_val_test,
        "no_source_overlap": overlap_val == overlap_test == overlap_val_test == 0,
    })

    report_path = Path(report)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(stats, indent=2), encoding="utf-8")
    print(json.dumps(stats, indent=2))
    return stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--xlsx", default="ai/data/WikiLarge_Cleaned_Organized.xlsx")
    parser.add_argument("--out", default="ai/data/processed")
    parser.add_argument("--report", default="reports/data_report.json")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    main(args.xlsx, args.out, args.report, args.seed)
