# Google Colab Notebook Debug Report

## Files Modified

- `ai/notebooks/train_text_simplification_colab.ipynb`
- `ai/notebooks/train_text_simplification_colab_FIXED.ipynb`
- `ai/training/train.py`
- `ai/evaluation/evaluate_model.py`
- `ai/requirements-train.txt`
- `backend/requirements.txt`

## Errors Found and Fixes Applied

### 1. Notebook executed outside Google Colab

- **Observed error:** `No module named 'google.colab'`
- **Root cause:** The notebook contains a Colab-only Drive import but was also executed in the local VS Code Python kernel.
- **Fix:** Added an `IN_COLAB` environment check. The Drive mount runs only in Colab; local validation uses the project working directory.

### 2. NVIDIA GPU check was not Colab-compatible

- **Observed error:** `nvidia-smi` was reported as an unknown Windows command.
- **Root cause:** The notebook was run locally or in a non-Colab shell.
- **Fix:** PyTorch CUDA detection is now used. In Colab, the notebook raises a clear instruction to select a T4 GPU before training.

### 3. Invalid pip dependency syntax

- **Observed error:** `Invalid requirement: "'transformers"`
- **Root cause:** Package requirement strings were quoted inside an IPython shell command.
- **Fix:** Dependency installation now uses `subprocess.check_call` and explicitly pinned package names.

### 4. Notebook dependency versions were not controlled

- **Root cause:** Broad `>=` constraints can mix incompatible Transformers, Hugging Face Hub, Datasets, Accelerate, Evaluate, and Protobuf releases.
- **Fix:** The notebook pins:
  - `transformers==4.41.2`
  - `datasets==2.19.1`
  - `accelerate==1.1.1`
  - `huggingface-hub==0.23.2`
  - `evaluate==0.4.2`
  - `rouge-score==0.1.2`
  - `sacrebleu==2.4.2`
  - `bert-score==0.3.13`
  - `pandas==2.2.2`
  - `openpyxl==3.1.5`
  - `sentencepiece==0.2.1`
  - `protobuf==4.25.3`
  - `pyarrow==16.1.0`

No Torch upgrade is performed in the notebook, so the Colab-provided PyTorch/CUDA environment is preserved.

### 5. Dataset variable was undefined

- **Observed error:** `NameError: name 'DATA_XLSX' is not defined`
- **Root cause:** Execution continued after the failed Drive-mount cell.
- **Fix:** Added ordered environment, package, GPU, and Drive cells. Dataset path variables are initialized before preprocessing.

### 6. `/content/train.csv` did not exist

- **Observed error:** `FileNotFoundError` when loading datasets.
- **Root cause:** The split-preprocessing cell failed and never created the CSV files.
- **Fix:** Preprocessing now always validates the dataset and writes train, validation, and test CSV files before `load_dataset` runs.

### 7. Dataset splitting was inconsistent

- **Root cause:** The notebook had its own simplified cleaning/splitting implementation.
- **Fix:** The notebook now uses the same seed (`42`), normalized source keys, source-grouped SHA-256 buckets, conflicting-source removal, and target-overlap removal as `ai/preprocessing/prepare_data.py`.

### 8. Transformer training argument compatibility

- **Root cause:** Training configurations can differ across Transformers releases.
- **Fix:** The notebook uses `evaluation_strategy="epoch"` with the pinned Transformers 4.41.2 package and explicitly sets save strategy, best metric, early stopping, seed, and data seed.

### 9. Incomplete resume logic

- **Root cause:** Resume behavior was not reliably limited to existing checkpoints.
- **Fix:** The notebook finds the latest `checkpoint-*` directory and passes it to `trainer.train(resume_from_checkpoint=...)`.

### 10. BLEU reference shape

- **Root cause:** SacreBLEU requires reference columns, so the old evaluation shape can produce incorrect reference handling.
- **Fix:** BLEU now uses `references=[references]`, where `references` is the list of held-out reference sentences.

### 11. Notebook/CSV and backend model compatibility

- **Root cause:** The export must contain a tokenizer and Seq2Seq config in the exact backend location.
- **Fix:** The final output is saved with `trainer.save_model()` and `tokenizer.save_pretrained()` into `backend/models/simplifier`, plus `model_metadata.json`.

## Notebook Validation

Validated locally:

- Fixed notebook JSON loads successfully.
- Both notebook copies contain 14 cells.
- All code cells pass Python `ast.parse`.
- Python project compilation passed.
- Pytest result: **10 passed, 1 skipped**.
- The skipped test is the real-model inference test because no trained model weights are installed.
- Data preprocessing was independently executed: 95,542 valid records and zero source overlap.
- Both notebook copies were recreated with cleared stale outputs.
- The local project-root discovery was verified and resolves to `C:\Users\BOosha\Desktop\Text-Simplification`.
- Every code cell passes Python syntax parsing.
- The evaluation packages `evaluate`, `rouge_score`, `sacrebleu`, and `bert_score` were installed and import successfully in the local virtual environment.

## Latest Compatibility Corrections

### 1. Local notebook working directory

- **Observed error:** `DATA_XLSX` pointed to `ai/notebooks/ai/data/...`.
- **Root cause:** Jupyter kernels do not always use the repository root as the working directory.
- **Fix:** The notebook climbs from the current directory to the nearest directory containing `ai/data/WikiLarge_Cleaned_Organized.xlsx`.

### 2. Transformer evaluation argument

- **Observed error:** `Seq2SeqTrainingArguments.__init__()` rejected `evaluation_strategy`.
- **Root cause:** Installed Transformers versions expose `eval_strategy` or `evaluation_strategy` depending on release.
- **Fix:** The original notebook now inspects the constructor signature and selects the supported argument. The fixed copy uses `eval_strategy="epoch"`, which is supported by the pinned Transformers 4.41.2 package.

### 3. Stale notebook execution outputs

- **Observed issue:** Older `NameError`, `ModuleNotFoundError`, path, and argument diagnostics remained attached to cells.
- **Fix:** Execution counts and outputs were cleared from both notebook copies.

## Evaluation-Cell Correction

- The evaluation cell reloads `OUTPUT_DIR` when a trained export exists but training variables are not available in the current kernel.
- If no trained export exists, evaluation prints a skip message instead of attempting inference with an untrained base model or producing a `NameError`.
- It uses `torch.inference_mode()` and verifies that generated prediction count equals test source count.
- It rejects an empty test split instead of attempting metric division on empty data.
- Both notebook copies were synchronized and stale execution errors were cleared.

## Latest Accelerate Compatibility Fix

- **Observed error:** `Using the Trainer with PyTorch requires accelerate>=1.1.0`.
- **Root cause:** The traceback came from a local VS Code kernel (`IN_COLAB=False`). The dependency cell only installs packages in Colab, so the active kernel kept its existing Transformers/Accelerate versions. The notebook's prior Accelerate pin (`0.30.1`) was also below the requirement reported by the active Transformers installation.
- **Fix:** Updated the notebook and training requirements to pin `accelerate==1.1.1`. The Trainer setup now checks `accelerate.__version__` and emits a restart/install instruction if it is below `1.1.0`.
- **Local-training guard:** The Trainer cell now explicitly blocks training outside Google Colab, consistent with the T4 GPU requirement and avoiding accidental expensive training on Windows.
- **Colab setup behavior:** The install cell tells the user to restart the runtime and rerun all cells after installing pinned dependencies.
- **Verification:** With `accelerate==1.1.1`, the local environment successfully constructed `Seq2SeqTrainingArguments` without starting training. This was a configuration smoke test only, not GPU training.

No GPU training was executed locally and no training metrics were fabricated.

## Local Execution Cascade Fix

- **Observed errors:** After the intended non-Colab GPU guard raised, manually running later cells caused `NameError: trainer is not defined` during training and export.
- **Root cause:** The guard stopped the Trainer setup cell, but later notebook cells still assumed model and Trainer variables had been initialized.
- **Fix:** Both notebooks now skip model loading, training, checkpoint resume, export, sample inference, evaluation, and archive download when run outside Colab. Training setup initializes explicit state flags and leaves the Trainer unset; each dependent cell checks the appropriate state before accessing those variables. In Colab, training still requires an available CUDA GPU and reports a clear setup error otherwise. Evaluation also skips until a trained export exists.
- **Verification:** Both notebook files load as JSON, contain 14 cells, and all code cells pass Python AST parsing. Training-dependent outputs and counts were cleared again after the reported errors. No local model training or GPU training was run.

## Follow-up VS Code Diagnostics

- Both training notebooks now detect Colab without static `google.colab` imports and load Drive/download helpers dynamically, preserving Colab behavior while avoiding Pylance missing-import warnings.
- The stale error outputs in the training-dependent cells were removed. The local no-GPU path was executed safely; training, export, sample inference, evaluation, and archive download all skip without `NameError`.

## Colab Steps

1. Upload `WikiLarge_Cleaned_Organized.xlsx` to:
   `MyDrive/Text-Simplification/ai/data/WikiLarge_Cleaned_Organized.xlsx`
2. Open `ai/notebooks/train_text_simplification_colab.ipynb` or `train_text_simplification_colab_FIXED.ipynb`.
3. Select **Runtime > Change runtime type > T4 GPU**.
4. Run every cell from top to bottom in order. If running in local VS Code, training and dependent operations will print skip messages; that is expected.
5. In Colab, if a dependency was installed or loaded incorrectly, restart the runtime after installation and rerun every cell from the beginning.
6. Default settings use:
   - FLAN-T5 Small
   - Seed 42
   - Batch size 8
   - Gradient accumulation 2
   - One epoch
   - Early stopping patience 2
7. The final model is exported to:
   `MyDrive/Text-Simplification/backend/models/simplifier`
8. Checkpoints are stored in:
   `MyDrive/Text-Simplification/backend/models/simplifier_ckpt`
9. Evaluation and samples are saved under the Drive project's `reports/` directory.
10. Download the model ZIP when the final export cell requests it.

## Manual Remaining Steps

- Run the notebook on a T4 GPU.
- Download or copy the exported model into the local `backend/models/simplifier` directory.
- Run the FastAPI server and real-model test.
- Execute the held-out evaluation.
- Record only actual SARI, BLEU, ROUGE, readability, and BERTScore values if enabled.
