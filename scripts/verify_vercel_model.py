import hashlib
import subprocess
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


def hydrate_lfs_weights() -> None:
    try:
        result = subprocess.run(
            [
                "git",
                "lfs",
                "pull",
                "--include=backend/models/simplifier/model.safetensors",
            ],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError as exc:
        raise SystemExit(
            "Git LFS is unavailable in the build environment; cannot hydrate model weights."
        ) from exc
    except subprocess.CalledProcessError as exc:
        details = (exc.stdout or "") + (exc.stderr or "")
        raise SystemExit(f"Git LFS could not hydrate model weights:\n{details}") from exc

    if result.stdout.strip():
        print(result.stdout.strip())


def verify_model() -> None:
    missing = [
        name
        for name in MODEL_FILES
        if name != WEIGHTS.name and not (MODEL_DIR / name).is_file()
    ]
    if missing:
        raise SystemExit(f"Required model files are missing: {', '.join(missing)}")

    if not WEIGHTS.is_file():
        hydrate_lfs_weights()
    if not WEIGHTS.is_file():
        raise SystemExit("Model weights are missing after Git LFS hydration.")

    actual_size = WEIGHTS.stat().st_size
    actual_hash = sha256_file(WEIGHTS)
    if actual_size != EXPECTED_SIZE or actual_hash != EXPECTED_SHA256:
        hydrate_lfs_weights()
        if not WEIGHTS.is_file():
            raise SystemExit("Model weights are missing after Git LFS hydration.")
        actual_size = WEIGHTS.stat().st_size
        actual_hash = sha256_file(WEIGHTS)

    if actual_size != EXPECTED_SIZE:
        raise SystemExit(
            f"Model weights have size {actual_size}; expected {EXPECTED_SIZE} bytes."
        )
    if actual_hash != EXPECTED_SHA256:
        raise SystemExit(
            f"Model weights SHA256 is {actual_hash}; expected {EXPECTED_SHA256}."
        )

    print(
        f"Verified all {len(MODEL_FILES)} model files; "
        f"weights size={actual_size} bytes, SHA256={actual_hash}."
    )


if __name__ == "__main__":
    verify_model()
