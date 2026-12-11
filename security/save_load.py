import hashlib
import json
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

from engine.state import GameState
from security.security import log_event

DEFAULT_SAVE_PATH = Path("savegame.json")


def _state_to_dict(state: GameState) -> Dict[str, Any]:
    """Convert a GameState instance into a JSON-serializable dictionary."""
    data: Dict[str, Any] = {
        "player_name": state.player_name,
        "current_location": state.current_location,
        "visited_locations": list(state.visited_locations),
        "running": bool(state.running),
        "ending": state.ending,
    }
    # Include optional attributes if added by teammates later
    for attr in ("inventory", "flags", "health"):
        if hasattr(state, attr):
            data[attr] = getattr(state, attr)
    return data


def _dict_to_state(data: Dict[str, Any]) -> GameState:
    """Reconstruct a GameState instance from validated save data."""
    loaded = GameState(player_name=str(data.get("player_name", "Player")))
    loaded.current_location = str(data.get("current_location", "University Library"))
    visited = data.get("visited_locations", [loaded.current_location])
    loaded.visited_locations = list(visited) if isinstance(visited, list) else [loaded.current_location]
    loaded.running = bool(data.get("running", True))
    loaded.ending = data.get("ending", None)

    for attr in ("inventory", "flags", "health"):
        if attr in data:
            setattr(loaded, attr, data[attr])
    return loaded


def _compute_hash(payload: Dict[str, Any]) -> str:
    """Compute a deterministic SHA-256 digest over canonical JSON."""
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def save_game(state: GameState, filepath: Path = DEFAULT_SAVE_PATH) -> bool:
    """Save GameState and its SHA-256 integrity hash to disk."""
    try:
        state_dict = _state_to_dict(state)
        wrapper = {
            "state": state_dict,
            "sha256": _compute_hash(state_dict),
        }
        filepath.write_text(json.dumps(wrapper, indent=2), encoding="utf-8")
        log_event("SAVE_ATTEMPT", "SUCCESS", f"File={filepath.name} Location={state.current_location}")
        return True
    except (OSError, TypeError, AttributeError) as exc:
        log_event("SAVE_ATTEMPT", "FAIL", f"File={filepath.name} Error={type(exc).__name__}")
        return False


def load_game(filepath: Path = DEFAULT_SAVE_PATH) -> Tuple[Optional[GameState], str]:
    """
    Load GameState and verify its SHA-256 hash.
    Returns (GameState_or_None, message).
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

        restored_state = _dict_to_state(state_dict)
        log_event("LOAD_ATTEMPT", "SUCCESS", f"File={filepath.name} Location={restored_state.current_location}")
        return restored_state, "Game loaded successfully."

    except (OSError, json.JSONDecodeError, ValueError, TypeError) as exc:
        log_event("LOAD_ATTEMPT", "FAIL", f"File={filepath.name} Reason=SAVE_TAMPERED Error={type(exc).__name__}")
        return None, "Save file could not be loaded (corrupted or tampered)."
