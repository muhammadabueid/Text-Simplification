# SimpleText - English Text Simplification

SimpleText is a FastAPI application with a bilingual English/Arabic web interface. It simplifies English text with a fine-tuned `google/flan-t5-small` sequence-to-sequence model. Simplification can omit or change details; the output should be reviewed when factual precision matters.

## Project status and provenance

- The final model files are in `backend/models/simplifier`; the model weights are tracked with Git LFS.
- The project-owner-reported best checkpoint is `checkpoint-14691`, with validation loss `1.1878279447555542`. The owner also reports a SHA256 byte comparison against the final model weights. The checkpoint copy is not present in this checkout, so that comparison cannot be independently repeated here.
- The project-owner-verified evaluation used 8,500 ordered test records and the model associated with `checkpoint-14691`. The raw report files are in `ai/reports/`.
- The canonical 8,500-row Drive test file is now present at `ai/data/processed/test.csv`. Its ordered `source,target` pairs were validated against all records in `ai/reports/samples_test.csv`. The previous 8,455-row file is preserved as `ai/data/processed/test.csv.pre-sync-8455.bak`.
- [ai/reports/EVALUATION_PROVENANCE.md](./ai/reports/EVALUATION_PROVENANCE.md) records the verified dataset synchronization and the remaining evaluation provenance limits.

## Model and fine-tuning

The model architecture is `T5ForConditionalGeneration`, based on `google/flan-t5-small`. Recorded fine-tuning settings:

| Setting | Value |
|---|---:|
| Epochs | 4 |
| Learning rate | 5e-05 |
| Per-device batch size | 8 |
| Gradient accumulation steps | 2 |
| Random seed | 42 |
| Task prefix | `simplify: ` |
| Maximum input tokens | 128 |
| Maximum new tokens | 128 |
| Beams | 4 |
| No-repeat n-gram size | 3 |

Training and inference code are in `ai/training/`, `ai/notebooks/`, and `backend/services/simplifier.py`. The selected checkpoint and validation loss above are project-owner-provided verification; the numbered checkpoint files are not included in this checkout.

## Reported evaluation

These are the values in `ai/reports/model_evaluation.json`; they are reported results, not a new evaluation run:

| Metric | Value |
|---|---:|
| SARI | 49.17400553068085 |
| BLEU | 42.3865543238891 |
| ROUGE-1 | 0.6377142154421416 |
| ROUGE-2 | 0.48654842210331534 |
| ROUGE-L | 0.6050409973060871 |
| ROUGE-Lsum | 0.6051427037003358 |
| BERTScore Precision | 0.9309 |
| BERTScore Recall | 0.9353 |
| BERTScore F1 | 0.9329 |
| Source Flesch Reading Ease | 47.32 |
| Prediction Flesch Reading Ease | 53.35 |
| Average source words | 22.70 |
| Average prediction words | 17.12 |
| Average word reduction | approximately 24.57% |

Reported generation settings: `simplify: ` prefix, maximum input length 128, maximum new tokens 128, 4 beams, no-repeat n-gram size 3, and batch size 16. The exact BERTScore model and full evaluation runtime details are not recorded in the JSON; see the provenance note before treating every setting as independently reproduced.

## Dataset and preprocessing

The source workbook is `ai/data/WikiLarge_Cleaned_Organized.xlsx`. `ai/preprocessing/prepare_data.py` normalizes source/target text, filters records, and writes train/validation/test CSVs plus a report. Historical project reports disagree on the test split size (8,500 vs. 8,455). The current local test file is the validated 8,500-row Drive copy; the former 8,455-row file remains in the `.pre-sync-8455.bak` backup.

Before any future replacement, make a separate backup and validate the `source,target` headers, row count, missing values, and ordered equality against the verified evaluation samples. Do not run preprocessing as a way to recreate the canonical test split.

## Requirements and Windows setup

Use Python 3.11 and PowerShell at the project root:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r ai\requirements-train.txt
Copy-Item .env.example .env
```

`ai/requirements-train.txt` includes `backend/requirements.txt` and the training/evaluation dependencies. The frontend is static HTML/CSS/JavaScript and has no separate package-manager build.

The model weights are tracked with Git LFS. For a fresh clone, install Git LFS before cloning and run `git lfs pull` if the model files are not hydrated.

## Run the application

The backend defaults to `backend/models/simplifier`; `MODEL_DIR` can override this in `.env`. The service loads both the tokenizer and model from the selected directory. The frontend uses same-origin requests when served by FastAPI.

```powershell
uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

- UI: http://127.0.0.1:8000
- API docs: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health
- Model info: http://127.0.0.1:8000/api/model-info

Example requests:

```json
POST /api/simplify
{"text":"The implementation of innovative methodologies facilitates improvements."}
```

```json
POST /api/analyze
{"text":"This is an example sentence."}
```

Empty input and input longer than `MAX_INPUT_CHARS` are rejected with HTTP 422. If the fine-tuned model cannot load and baseline use is disabled, simplification returns HTTP 503. The optional baseline (`ALLOW_BASELINE_MODEL=true`, `BASELINE_MODEL=google/flan-t5-base`) is not the fine-tuned model and must not be presented as its result.

## Evaluation tooling

`ai/evaluation/evaluate_model.py` evaluates the local processed test split. Its default batch size is 16; BERTScore is optional and its current implementation records F1 only. Its output location/schema does not fully match the preserved evaluation artifacts, so running it is not a reproduction of the reported result without resolving those differences. No full evaluation was run during this finalization.

## Tests

```powershell
python -m pytest -q
```

The real-model smoke test performs a short local inference if model dependencies and weights are available. The API contract tests use a fake engine and do not measure model quality.

## Limitations and future work

- Archive the numbered checkpoint copies with hashes alongside the evaluation artifacts; the synchronized test split and its pre-sync backup are now present locally.
- The BERTScore model/version and evaluation runtime metadata should be recorded in a future reproducible evaluation.
- The checked-in requirements pin Transformers 4.41.2, while the model config records 4.57.1. The local test environment used Transformers 5.26.0; clean-install compatibility with the pinned version has not been tested.
- Automatic metrics and a small set of examples do not prove that every simplification preserves meaning. Human review and explicitly documented baselines would be needed for broader quality claims.
