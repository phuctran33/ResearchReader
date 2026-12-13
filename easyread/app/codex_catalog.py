"""Read the local model catalog without loading user Codex settings."""
import json
from pathlib import Path


def models(home: Path):
    try:
        return json.loads((home / "models_cache.json").read_text(encoding="utf-8-sig")).get("models") or []
    except (OSError, ValueError, AttributeError):
        return []
