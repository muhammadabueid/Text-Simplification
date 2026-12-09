# SimpleText - Text Simplification Assistant

SimpleText is a FastAPI web application for simplifying English text. It uses a Hugging Face FLAN-T5 sequence-to-sequence model and includes a preserved bilingual dark dashboard interface.

## Honest project status

## Project Status

- The WikiLarge dataset was cleaned and preprocessed.
- The FLAN-T5-small model was fine-tuned for English text simplification.
- The trained model is included in `backend/models/simplifier`.
- Model evaluation was performed on a separate test set containing 8,500 samples.
- The project includes a bilingual English/Arabic web interface and a FastAPI backend.
- The model weights are stored using Git LFS.
## Windows 11 setup

Open PowerShell in VS Code at the project root.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r ai\requirements-train.txt
copy .env.example .env
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Prepare the real dataset

```powershell
python ai\preprocessing\prepare_data.py
```

This reads `ai/data/WikiLarge_Cleaned_Organized.xlsx`, detects the source/target columns, normalizes text, removes corrupted/conflicting records, creates source-grouped train/validation/test CSV files in `ai/data/processed`, and writes `reports/data_report.json`.

## Google Colab GPU training

1. Upload `WikiLarge_Cleaned_Organized.xlsx` to:
   `MyDrive/Text-Simplification/ai/data/WikiLarge_Cleaned_Organized.xlsx`
2. Upload or open `ai/notebooks/train_text_simplification_colab_FIXED.ipynb` or `ai/notebooks/train_text_simplification_colab.ipynb` in Google Colab.
3. Set Runtime > Change runtime type > T4 GPU.
4. Run all cells.
5. The notebook uses `google/flan-t5-small` by default for T4 practicality. It saves checkpoints to Drive and exports the final model to:
   `MyDrive/Text-Simplification/backend/models/simplifier`
6. It also exports `model_evaluation.json` to Drive.

Checkpoints are resumed automatically when `simplifier_ckpt/checkpoint-*` exists.

No full model training should be run on the local CPU machine.

## Local training

Only use this after data preparation and only when suitable local GPU resources are available:

```powershell
python ai\training\train.py --model google/flan-t5-small --epochs 3 --batch 8
```

The output is written to `backend/models/simplifier`. Test data is never passed to training or used for model selection.

## Install a trained model

## Model Files

The fine-tuned FLAN-T5-small model is included in:

```text
backend/models/simplifier/
```

The model weights are tracked using Git LFS.

Make sure Git LFS is installed before cloning the repository:

```powershell
git lfs install
git clone <repository-url>
```

If the model files are not downloaded automatically, run:

```powershell
git lfs pull
```

You can change the model location using `MODEL_DIR` in `.env`.
## Optional baseline testing

This downloads an un-fine-tuned baseline and is clearly labeled as such:

```text
ALLOW_BASELINE_MODEL=true
BASELINE_MODEL=google/flan-t5-base
```

Do not present baseline output as fine-tuned model quality.

## Start the application

```powershell
uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Open:

- UI: http://127.0.0.1:8000
- API docs: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health
- Model info: http://127.0.0.1:8000/api/model-info

## API

```json
POST /api/simplify
{"text":"The implementation of innovative methodologies facilitates improvements."}
```

```json
POST /api/analyze
{"text":"This is an example sentence."}
```

Empty text and text above `MAX_INPUT_CHARS` are rejected with HTTP 422. If the model files are missing or the model cannot be loaded, the API returns HTTP 503.

## Evaluate

After a model is available:

```powershell
python -m ai.evaluation.evaluate_model --model google/flan-t5-base --limit 500
python -m ai.evaluation.evaluate_model --model backend\models\simplifier --limit 500
```

The script evaluates the held-out test split using SARI, BLEU, ROUGE, readability, sentence-length reduction, and optional BERTScore. SARI is the primary metric. Add `--bertscore` only when the environment can support it.

Results:

- `reports/model_evaluation.json`
- `reports/eval_<model>.json`
- `reports/samples_<model>.csv`

Metric values and examples are written only from real model output.

## Tests

```powershell
python -m pytest -q
```

Mocked API tests test the HTTP contract and do not claim model quality. `tests/test_model_real.py` skips unless a fine-tuned or explicitly enabled baseline model is available.

## Environment settings

See `.env.example`:

- `MODEL_DIR`
- `ALLOW_BASELINE_MODEL`
- `BASELINE_MODEL`
- `MAX_INPUT_CHARS`
- `CORS_ORIGINS`
