from datetime import datetime
from pathlib import Path
from typing import Optional

LOG_FILE = Path("audit_log.txt")


def log_event(event_type: str, status: str = "INFO", details: str = "") -> None:
    """Append one timestamped event line to audit_log.txt."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    parts = [timestamp, event_type]
    if status:
        parts.append(status)
    if details:
        parts.append(details)
    line = " - ".join(parts) + "\n"
    try:
        with LOG_FILE.open("a", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass


def prompt_int(prompt: str, min_val: int, max_val: int, context: str = "menu") -> int:
    """Safely read an integer in [min_val, max_val], re-prompting on invalid input."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print(f"Invalid choice. Please enter a number from {min_val} to {max_val}.")
            log_event("INPUT_INVALID", "FAIL", f"Context={context} Raw={raw!r}")
            continue

        if min_val <= value <= max_val:
            return value

        print(f"Invalid choice. Please enter a number from {min_val} to {max_val}.")
        log_event("INPUT_INVALID", "FAIL", f"Context={context} OutOfRange={value}")


def prompt_optional_int(
    prompt: str, min_val: int, max_val: int, context: str = "menu"
) -> Optional[int]:
    """Read an integer in [min_val, max_val], or None if the user presses Enter."""
    while True:
        raw = input(prompt).strip()
        if raw == "":
            return None
        try:
            value = int(raw)
        except ValueError:
            print(f"Invalid choice. Please enter a number from {min_val} to {max_val}, or press Enter.")
            log_event("INPUT_INVALID", "FAIL", f"Context={context} Raw={raw!r}")
            continue

        if min_val <= value <= max_val:
            return value

        print(f"Invalid choice. Please enter a number from {min_val} to {max_val}, or press Enter.")
        log_event("INPUT_INVALID", "FAIL", f"Context={context} OutOfRange={value}")


def prompt_non_empty(prompt: str, context: str = "input") -> str:
    """Prompt until non-empty text is entered."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")
        log_event("INPUT_INVALID", "FAIL", f"Context={context} EmptyInput=True")
