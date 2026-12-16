# Evaluation provenance and synchronization status

This note separates artifacts inspected in the current checkout from verification details supplied by the project owner. The original `model_evaluation.json` was restored from an exact downloaded copy (SHA256 `704b0f64ecc7d53f202ea1c46da14e60249142e0c8462e00db03af46b4c76cc4`); its metrics were not regenerated or edited. `samples_test.csv` was not edited.

## Checkpoint selection and weights

The project-owner-reported best checkpoint is `checkpoint-14691`, with validation loss `1.1878279447555542`; `checkpoint-19588` was not selected. The training code selects the best model using `eval_loss` with lower values preferred (`load_best_model_at_end=True`, `greater_is_better=False`).

The owner reports that SHA256 comparison established byte-for-byte identity between:

- `backend/models/simplifier/model.safetensors`
- `backend/models/simplifier_ckpt_v2/checkpoint-14691/model.safetensors`

The owner further reports that the final weights differ from checkpoint-19588. The numbered checkpoint files and `backend/models/simplifier_ckpt_v2/` are not present in this checkout, so this audit could not repeat the comparison or independently verify the validation loss/checkpoint selection.

The local final model file exists and its SHA256 at this audit was:

```text
41460F5A10C08C7DE165651365A0230FFBFB126FCFF8E1415B51738B4CADFB88
```

This is a fingerprint of the current local file only; it is not a checkpoint-to-final comparison. Local `model_metadata.json` records `google/flan-t5-small` and the supplied training settings. `config.json` identifies `T5ForConditionalGeneration`. The evaluation JSON records the final model directory path, but does not contain a weights hash or checkpoint identifier.

## Test dataset

The canonical Drive file is now present as `ai/data/processed/test.csv`. It has exactly 8,500 records, `source,target` columns, and no blank values. Every row matched in order against `ai/reports/samples_test.csv`, mapping `source` to `source` and `target` to `reference`.

The synchronized test file's SHA256 is `9FB740C0D144F522FDB29A45F84070DEB0192778F65958379746A8C35A1F22AA`. The previous 8,455-row copy remains preserved as `ai/data/processed/test.csv.pre-sync-8455.bak` (SHA256 `D89799F41F6AF9753A77C33C41D2D766692655B9DF0947406AADCDECCB656E2C`). Historical `reports/data_report.json` records 8,500 rows, while `reports/notebook_data_report.json` records 8,455; the current canonical file was validated directly, rather than inferred from those reports.

The evaluation `samples_test.csv` has 8,500 records and contains `source,prediction,reference`. Its first 20 records match the 20 examples stored in `model_evaluation.json`. The full ordered source/reference comparison against the synchronized test CSV passed.

## Reported metrics

Values below are preserved from `ai/reports/model_evaluation.json` and were not recalculated:

| Metric | Reported value |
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
| Average word reduction | approximately 24.57% (owner-reported) |

## Generation settings

The reported run settings are: task prefix `simplify: `, maximum input length 128, maximum new tokens 128, 4 beams, no-repeat n-gram size 3, and batch size 16.

These agree with the evaluation settings in the saved training notebook, but the checked-in notebook has no execution records or outputs. Its evaluation code writes under the project root `reports/`, not `ai/reports/`. The standalone evaluation script also writes to root `reports/` and its BERTScore branch records F1 only.

## BERTScore evidence gap

The preserved evaluation JSON contains Precision, Recall, and F1. The saved notebook sets `RUN_BERTSCORE = False`; when enabled, it writes only a mean F1 value. The standalone script likewise has an opt-in BERTScore flag and records F1 only. No project artifact identifies the BERTScore model/revision or reproduces the three-value JSON object.

Therefore the reported BERTScore values are preserved as supplied, but the exact BERTScore execution/configuration is not independently verified by the checked-in code.

## Runtime/dependency compatibility

The checked-in backend requirements pin Transformers 4.41.2, while the local model config records Transformers 4.57.1. The environment used for the backend tests had Transformers 5.26.0. The backend tests and a short real-model smoke inference passed in that installed environment; compatibility with a clean installation of the pinned 4.41.2 version was not tested. No dependency pins were changed.

## Application integration inspected

The backend defaults to `backend/models/simplifier` (`backend/config.py`), loads the tokenizer and model from that same directory (`backend/services/simplifier.py`), and applies the `simplify: ` prefix, 128-token input limit, 128 maximum new tokens, 4 beams, and no-repeat n-gram size 3. The frontend posts to the same-origin `/api/simplify` endpoint. No application architecture changes were required.

## Remaining verification steps

1. If checkpoint-level reproducibility is needed, make the checkpoint-14691 and checkpoint-19588 artifacts available and retain the actual hashes and validation log.
2. Record the BERTScore model/revision and the exact code/runtime used for the reported three-value result.

No full evaluation or retraining was performed for this finalization.
