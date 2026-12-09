# Technical Audit and Completion Status

## Existing functionality

- FastAPI application serves `/health`, `/api/model-info`, `/api/analyze`, and `/api/simplify`.
- The frontend is a bilingual English/Arabic dark dashboard and connects to the simplify API.
- Dataset preprocessing, source-grouped splitting, local training, and evaluation scripts exist.
- Mocked API tests cover validation and unavailable-model behavior.
- The real-model test skips cleanly if no model is installed.

## Dataset findings

The workbook uses a sheet with `Original Text (source)` and `Simplified Text (target)` columns. The preprocessing pipeline now:

- Detects the workbook sheet and source/target columns by name.
- Normalizes whitespace and PTB tokenization artifacts.
- Drops missing values and corrupted mojibake text.
- Removes identical/empty pairs.
- Finds conflicting source groups and removes them.
- Uses SHA-256 plus a reproducible seed for source-grouped splitting.
- Removes target text present in the training split from validation/test.
- Writes train, validation, and test CSV files plus a JSON quality report.

## Implemented and verified
- Real Excel workbook loading found the `Dataset` sheet and actual `Original Text (source)` / `Simplified Text (target)` columns.
- Reproducible preprocessing completed: 123,862 original rows, 95,542 valid records, 28,320 removed records.
- Final split sizes: 78,348 train, 8,694 validation, 8,500 test.
- Source overlap across train/validation/test is confirmed as zero.
- Python source compilation passed.
- Colab notebook JSON was validated with 14 cells.
- Automated tests passed: 10 passed, 1 real-model test skipped because no trained model is installed.
- FastAPI startup passed; UI returned HTTP 200; `/health`, `/api/model-info`, and `/api/analyze` returned valid responses.
- `/health` correctly reports degraded while no trained/baseline model is loaded.

## Implemented but not executed locally

- Real Hugging Face fine-tuning.
- Real held-out SARI/BLEU/ROUGE/BERTScore evaluation.
- Real model inference.

## Requires Google Colab GPU execution

- FLAN-T5 fine-tuning.
- Checkpoint saving/resume.
- Final model export.
- Production-quality test-set evaluation.

## Requires manual user action

- Place the dataset in the configured Drive location for Colab.
- Run the Colab notebook with a T4 GPU.
- Download or save the exported model into `backend/models/simplifier`.

## Remaining limitations

- Login and sign-up are intentionally front-end demonstrations and do not provide authenticated accounts.
- Metric limitations: SARI is useful for simplification edits but is not a complete measure of meaning or fluency; BLEU/ROUGE have known limitations for paraphrases; BERTScore is optional.
- Readability and word-reduction values are statistical measures, not proof of grammatical correctness or meaning preservation.
