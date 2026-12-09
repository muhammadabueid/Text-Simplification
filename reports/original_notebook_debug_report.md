# Original Colab Notebook Debug Report

## Scope and Deliverables

- Created `ai/notebooks/original_colab_notebook_FIXED.ipynb`.
- Kept `ai/notebooks/original_colab_notebook.ipynb` unchanged as the backup.
- No backend, frontend, preprocessing, data, or unrelated project files were modified.

The original notebook has 13 code cells and no Markdown cells. The fixed copy preserves its cell order, explanations, data source, cleaning steps, visualizations, and FLAN-T5 Base model. Outputs were cleared only from cells whose earlier code/output was erroneous; saved analysis and plots in the other cells were preserved.

## Confirmed Issues and Corrections

### 1. Colab-only download import fails outside Colab

- **Location:** Cell 1 (zero-based cell 0), the final CSV download block.
- **Cause:** `from google.colab import files` was unconditional. The active local environment does not provide `google.colab`.
- **Correction:** Import and download only when the Colab module is available. If only `google.colab` is missing, the notebook prints a message and keeps the generated CSV in the current directory. Other import errors are re-raised.
- **Effect on Colab:** The existing `files.download("WikiLarge_Cleaned.csv")` behavior remains.
- **Editor diagnostics:** The fixed copy uses a dynamic optional import so Pylance does not report the Colab-only module as a missing import.

### 2. Raw text columns were retained in tokenized samples

- **Location:** Cell 9 (zero-based cell 8), the `dataset.map(...)` call.
- **Cause:** `Dataset.map` retains the input columns by default. This left `source` and `target` strings alongside token IDs in `tokenized_dataset`. Cell 11 then passed those records to `DataCollatorForSeq2Seq`, which expects tokenized numeric features and raised a tensor-conversion `ValueError` for `source`.
- **Correction:** Added `remove_columns=dataset["train"].column_names` to the mapping call. The original source dataset, its splits, and preprocessing function are unchanged; only the tokenized output now contains model-ready fields.
- **Verification:** Confirmed that the installed `Dataset.map` retains columns by default. Reproduced the collator error with raw text fields using a local synthetic tokenizer and verified that the tokenized-only batch produces tensors with the expected shapes.

## Checks and Findings

- **Notebook structure:** Both files contain 13 cells in the same order. The functional bug fixes are in cells 1 and 9; the later Jupyter compatibility update changed only the package-install magic in the fixed copy. The original notebook's analyses and plots remain preserved.
- **Python/Jupyter syntax:** All code cells in the fixed copy passed syntax parsing after applying IPython's input transformation, including its `%pip` commands.
- **Dataset and columns:** The unchanged source is `eilamc14/wikilarge-clean`. Hugging Face dataset metadata confirms the `train`, `validation`, and `test` splits and the `source` and `target` string columns.
- **Preprocessing:** The existing cleaning steps and split usage are unchanged. No new split or dataset was introduced.
- **Model/tokenizer:** Both still use `google/flan-t5-base`. The tokenizer and model load from the same model identifier.
- **GPU check:** The existing cell checks `torch.cuda.is_available()` before querying GPU properties; the CPU branch does not query a GPU device.
- **Dependencies:** The notebook already installs `datasets`, `pandas`, `matplotlib`, `transformers`, and `sentencepiece`. No specific package-version conflict was reproduced in the available local environment, so package versions were not changed or pinned.
- **Notebook pip warnings:** Changed `!pip install` to `%pip install` in the fixed copy so Jupyter installs into the active kernel and does not report the `!pip` recommendation. The original backup remains unchanged.
- **Original preserved:** The original notebook SHA-256 before and after creating the fixed copy is identical: `3fefea82c3371b61754644636cb3dadf86962b55cc2c1d721f49b93e14ec3fc0`.
- **Files modified for the original-notebook deliverable:** The fixed notebook and this report. A follow-up to the Problems-panel screenshot also updated the two training notebooks listed below; the original backup remains untouched.

## Unresolved / Not Executed

- The full notebook was not executed. Doing so would download the dataset and FLAN-T5 Base weights; neither download nor model loading was necessary for the safe checks above.
- No Google Colab runtime or NVIDIA GPU was available for an actual Colab/GPU check.
- The original notebook contains data inspection, preprocessing, tokenization, dynamic-padding demonstration, and model loading; it does not contain a training loop. No training logic was added, in accordance with the debugging-only restriction.
- Package versions installed by the notebook remain unpinned; no incompatibility was observed, but Colab's future package resolution was not tested.

## Follow-up VS Code Problems-Panel Fixes

- [train_text_simplification_colab.ipynb](../ai/notebooks/train_text_simplification_colab.ipynb) and [train_text_simplification_colab_FIXED.ipynb](../ai/notebooks/train_text_simplification_colab_FIXED.ipynb) now detect Colab without static `google.colab` imports and load Drive/download helpers dynamically. Colab behavior is retained while Pylance no longer flags the optional module.
- Cleared old execution outputs and execution counts from the training-dependent cells in both training notebooks. Their current local non-Colab branch prints skip messages rather than raising the old GPU-only guard or leaving later cells to fail with `NameError`.
- The local skip path was executed without downloading a model or starting training; all training-dependent cells completed without exceptions.
- The original `original_colab_notebook.ipynb` remains byte-for-byte unchanged as previously requested. Its `!pip` lint warnings therefore remain in that backup; use `original_colab_notebook_FIXED.ipynb`, where those commands are `%pip`.
