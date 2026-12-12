import hashlib
import json
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

from security.security import log_event

DEFAULT_SAVE_PATH = Path("savegame.json")


def _compute_hash(state_dict: Dict[str, Any]) -> str:
    """Compute a deterministic SHA-256 hex digest over canonical JSON state."""
    canonical = json.dumps(state_dict, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def save_game(state: Dict[str, Any], filepath: Path = DEFAULT_SAVE_PATH) -> bool:
    """Save a game state dictionary along with a SHA-256 integrity hash."""
    if not isinstance(state, dict):
        log_event("SAVE_ATTEMPT", "FAIL", f"File={filepath.name} Reason=INVALID_STATE_TYPE")
        return False

    try:
        wrapper = {
            "state": state,
            "sha256": _compute_hash(state),
        }
        filepath.write_text(json.dumps(wrapper, indent=2), encoding="utf-8")
        log_event("SAVE_ATTEMPT", "SUCCESS", f"File={filepath.name}")
        return True
    except (OSError, TypeError) as exc:
        log_event("SAVE_ATTEMPT", "FAIL", f"File={filepath.name} Error={type(exc).__name__}")
        return False


def load_game(filepath: Path = DEFAULT_SAVE_PATH) -> Tuple[Optional[Dict[str, Any]], str]:
    """
    Load a game state dictionary and verify its SHA-256 hash.
    Returns (state_dict_or_None, status_message).
    """
    if not filepath.exists():
        log_event("LOAD_ATTEMPT", "FAIL", f"File={filepath.name} Reason=FILE_NOT_FOUND")
        return None, "No save file found."

    try:
        raw_obj = json.loads(filepath.read_text(encoding="utf-8"))
        if not isinstance(raw_obj, dict) or "state" not in raw_obj or "sha256" not in raw_obj:
            log_event("LOAD_ATTEMPT", "FAIL", f"File={filepath.name} Reason=MALFORMED_SAVE")
            return None, "Save file is corrupted or missing integrity data."

        state_dict = raw_obj["state"]
        stored_hash = raw_obj["sha256"]
        if not isinstance(state_dict, dict) or not isinstance(stored_hash, str):
            log_event("LOAD_ATTEMPT", "FAIL", f"File={filepath.name} Reason=INVALID_STRUCTURE")
            return None, "Save file structure is invalid."

        expected_hash = _compute_hash(state_dict)
        if expected_hash != stored_hash:
            log_event("LOAD_ATTEMPT", "FAIL", f"File={filepath.name} Reason=SAVE_TAMPERED")
            return None, "Tamper detected! Save file hash does not match."

        log_event("LOAD_ATTEMPT", "SUCCESS", f"File={filepath.name}")
        return state_dict, "Game loaded successfully."

    except (OSError, json.JSONDecodeError, TypeError, ValueError) as exc:
        log_event("LOAD_ATTEMPT", "FAIL", f"File={filepath.name} Reason=SAVE_TAMPERED Error={type(exc).__name__}")
        return None, "Save file could not be loaded (corrupted or tampered)."
