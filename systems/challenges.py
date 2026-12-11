from typing import Dict, Any

from engine.state import GameState
from security.security import log_event, prompt_int, prompt_non_empty


def computer_lab_override_challenge(state: GameState, max_attempts: int = 3) -> Dict[str, Any]:
    """
    Challenge 1 (Computer Lab):
    Decode a Caesar-shifted (+3) lockdown bypass word:
    Encoded display = 'DFFHVV' -> decoded answer = 'ACCESS'.
    """
    print("\n--- CHALLENGE: COMPUTER LAB LOCKDOWN TERMINAL ---")
    print("A terminal displays an encrypted door override: 'DFFHVV'")
    print("Clue: Each letter was shifted forward by 3 in the alphabet (e.g., A -> D).")

    attempts = 0
    while attempts < max_attempts:
        attempts += 1
        guess = prompt_non_empty(
            f"Attempt {attempts}/{max_attempts} - Enter the decoded override word: ",
            context="challenge_lab_terminal",
        ).upper()

        if guess == "ACCESS":
            log_event(
                "CHALLENGE_ATTEMPT",
                "SUCCESS",
                f"Challenge=LabTerminal Location={state.current_location} Attempts={attempts}",
            )
            print("Terminal accepted 'ACCESS'. Lockdown doors partially unlocked!")
            return {"passed": True, "attempts": attempts}

        log_event(
            "CHALLENGE_ATTEMPT",
            "FAIL",
            f"Challenge=LabTerminal Location={state.current_location} Attempt={attempts}",
        )
        print("Access denied. The terminal flashes a warning light.")

    print("Terminal locked out after reaching maximum attempts.")
    return {"passed": False, "attempts": attempts}


def tunnel_security_sweep_challenge(state: GameState) -> Dict[str, Any]:
    """
    Challenge 2 (Underground Tunnel / Security):
    Choose how to evade a campus security sweep / automated sensor grid.
    """
    inventory = getattr(state, "inventory", [])
    has_jammer = isinstance(inventory, list) and ("Signal Jammer" in inventory or "jammer" in [str(i).lower() for i in inventory])

    print("\n--- CHALLENGE: SECURITY SENSOR SWEEP ---")
    print("Motion sensors and a security sweep block the path ahead.")
    print("1. Use a Signal Jammer to spoof the sensors")
    print("2. Crawl quietly along the pipe shadows")
    print("3. Sprint straight past the checkpoint")

    choice = prompt_int("Select an option (1-3): ", 1, 3, context="challenge_sensor_sweep")

    if choice == 1:
        if has_jammer:
            log_event(
                "CHALLENGE_ATTEMPT",
                "SUCCESS",
                f"Challenge=SensorSweep Method=Jammer Location={state.current_location}",
            )
            print("Your Signal Jammer spoofs the sensors cleanly. You slip past undetected!")
            return {"passed": True, "attempts": 1}

        log_event(
            "CHALLENGE_ATTEMPT",
            "FAIL",
            f"Challenge=SensorSweep Method=JammerMissing Location={state.current_location}",
        )
        print("You reach for a Signal Jammer, but you don't have one! The sensor trips.")
        return {"passed": False, "attempts": 1}

    if choice == 2:
        # Succeeds if player has already visited Computer Lab or Security Office, otherwise risky
        if "Computer Lab" in state.visited_locations:
            log_event(
                "CHALLENGE_ATTEMPT",
                "SUCCESS",
                f"Challenge=SensorSweep Method=StealthWithLabInfo Location={state.current_location}",
            )
            print("Using what you saw in the Computer Lab, you time the sensor blind spots and pass!")
            return {"passed": True, "attempts": 1}

        log_event(
            "CHALLENGE_ATTEMPT",
            "FAIL",
            f"Challenge=SensorSweep Method=StealthNoInfo Location={state.current_location}",
        )
        print("A floor sensor clicks—security spots you before you can clear the gate.")
        return {"passed": False, "attempts": 1}

    log_event(
        "CHALLENGE_ATTEMPT",
        "FAIL",
        f"Challenge=SensorSweep Method=Sprint Location={state.current_location}",
    )
    print("Footsteps echo loudly—the alarm triggers and blocks your route.")
    return {"passed": False, "attempts": 1}
