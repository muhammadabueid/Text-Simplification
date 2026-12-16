import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "backend" / "models" / "simplifier"
WEIGHTS = MODEL_DIR / "model.safetensors"
EXPECTED_SIZE = 307_867_048
EXPECTED_SHA256 = "41460f5a10c08c7de165651365a0230ffbfb126fcff8e1415b51738b4cadfb88"
MODEL_FILES = (
    "config.json",
    "generation_config.json",
    "model.safetensors",
    "model_metadata.json",
    "special_tokens_map.json",
    "spiece.model",
    "tokenizer.json",
    "tokenizer_config.json",
    "training_args.bin",
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as model_file:
        for chunk in iter(lambda: model_file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_model() -> None:
    missing = [
        name
        for name in MODEL_FILES
        if not (MODEL_DIR / name).is_file()
    ]
    if missing:
        if WEIGHTS.name in missing:
            raise SystemExit(
                f"Model weights are missing at {WEIGHTS}. "
                "Enable Git LFS checkout in Vercel so the actual model file is present."
            )
        raise SystemExit(f"Required model files are missing: {', '.join(missing)}")

    actual_size = WEIGHTS.stat().st_size
    if actual_size != EXPECTED_SIZE:
        raise SystemExit(
            f"Model weights have size {actual_size}; expected {EXPECTED_SIZE} bytes. "
            "The file may be an unhydrated Git LFS pointer; enable Git LFS checkout in Vercel."
        )

    actual_hash = sha256_file(WEIGHTS)
    if actual_hash != EXPECTED_SHA256:
        raise SystemExit(
            f"Model weights SHA256 is {actual_hash}; expected {EXPECTED_SHA256}. "
            "Confirm Vercel's Git LFS checkout supplied the expected model."
        )

    print(
        f"Verified all {len(MODEL_FILES)} model files; "
        f"weights size={actual_size} bytes, SHA256={actual_hash}."
    )


if __name__ == "__main__":
    verify_model()
