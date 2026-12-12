# Escape the University
# Story and player choices

story = {
    "library": {
        "description": (
            "It is late at night during finals week. "
            "You are studying in the university library. "
            "Suddenly, the lights flicker and an emergency alarm goes off. "
            "The university is under lockdown and the main exit is locked. "
            "You must find a way to escape."
        ),

        "choices": {
            "1": "Go to the security office",
            "2": "Go to the computer lab",
            "3": "Search for the underground tunnel"
        },

        "next_scene": {
            "1": "security_office",
            "2": "computer_lab",
            "3": "underground_tunnel"
        }
    }
}

# Path 1: Security office

story["security_office"] = {
    "description": (
        "You enter the security office and find a worried guard. "
        "He tells you that the security system has stopped working. "
        "A spare keycard is locked inside the professor's office."
    ),

    "choices": {
        "1": "Go to the professor's office",
        "2": "Return to the library"
    },

    "next_scene": {
        "1": "professor_office",
        "2": "library"
    }
}

story["professor_office"] = {
    "description": (
        "You enter the professor's office and explain the situation. "
        "The professor tells you that the keycard can unlock "
        "the emergency exit."
    ),

    "choices": {
        "1": "Ask the professor for help",
        "2": "Return to the security office"
    },

    "next_scene": {
        "1": "emergency_exit",
        "2": "security_office"
    }
}

# Path 2: Computer lab

story["computer_lab"] = {
    "description": (
        "You enter the computer lab and find an IT technician. "
        "She explains that a system failure caused the lockdown. "
        "You need to solve a password puzzle to restore the security system."
    ),

    "choices": {
        "1": "Attempt the password puzzle",
        "2": "Return to the library"
    },

    "next_scene": {
        "1": "password_challenge",
        "2": "library"
    }
}

story["password_challenge"] = {
    "description": (
        "You sit in front of the computer. "
        "The screen asks for a password to restore the system. "
        "The technician offers to give you a clue."
    ),

    "choices": {
        "1": "Ask for a clue and attempt the puzzle",
        "2": "Return to the computer lab"
    },

    "next_scene": {
        "1": "system_recovery",
        "2": "computer_lab"
    }
}

# Path 3: Underground tunnel

story["underground_tunnel"] = {
    "description": (
        "You discover a hidden entrance beneath the university. "
        "A janitor is standing near the entrance. "
        "He warns you that the tunnel is dark and difficult to navigate."
    ),

    "choices": {
        "1": "Ask the janitor for help",
        "2": "Return to the library"
    },

    "next_scene": {
        "1": "tunnel_challenge",
        "2": "library"
    }
}

story["tunnel_challenge"] = {
    "description": (
        "You enter the dark tunnel with a flashlight. "
        "You reach a point where the tunnel splits into two directions. "
        "You must find the correct way out."
    ),

    "choices": {
        "1": "Attempt the navigation challenge",
        "2": "Return to the tunnel entrance"
    },

    "next_scene": {
        "1": "tunnel_escape",
        "2": "underground_tunnel"
    }
}

# Final scenes

story["emergency_exit"] = {
    "description": (
        "You reach the emergency exit. "
        "The door requires a keycard to unlock."
    ),

    "choices": {
        "1": "Use the keycard",
        "2": "Return to the professor's office"
    },

    "next_scene": {
        "1": "ending_escape",
        "2": "professor_office"
    }
}

story["system_recovery"] = {
    "description": (
        "You reach the security system recovery screen. "
        "Restoring the system could unlock the campus doors "
        "and help everyone escape."
    ),

    "choices": {
        "1": "Restore the security system",
        "2": "Return to the computer lab"
    },

    "next_scene": {
        "1": "ending_hero",
        "2": "computer_lab"
    }
}

story["tunnel_escape"] = {
    "description": (
        "You reach the end of the underground tunnel. "
        "The exit appears to be blocked."
    ),

    "choices": {
        "1": "Continue searching for an exit",
        "2": "Stay and wait for help"
    },

    "next_scene": {
        "1": "ending_escape",
        "2": "ending_trapped"
    }
}

# Ending 1: Successful escape

story["ending_escape"] = {
    "description": (
        "Congratulations! You successfully escaped the university. "
        "You are finally safe outside."
    ),
    "choices": {},
    "next_scene": {}
}

# Ending 2: Campus hero

story["ending_hero"] = {
    "description": (
        "You successfully restored the security system. "
        "The campus doors unlock and everyone escapes safely. "
        "You are the hero of the university!"
    ),
    "choices": {},
    "next_scene": {}
}

# Ending 3: Trapped inside

story["ending_trapped"] = {
    "description": (
        "You are unable to find a way out. "
        "You decide to wait for help until morning. "
        "Unfortunately, your escape mission has failed."
    ),
    "choices": {},
    "next_scene": {}
}

# Branching logic based on items and challenge results

def get_next_scene(current_scene, choice, inventory, flags):
    choice = str(choice)

    # Check if the choice is valid
    if choice not in story[current_scene]["next_scene"]:
        return current_scene

    # Check if the player has a keycard
    if current_scene == "emergency_exit" and choice == "1":
        if "keycard" not in inventory:
            print("You need a keycard to unlock the door.")
            return current_scene

    # Check if the password challenge was completed
    if current_scene == "password_challenge" and choice == "1":
        if not flags.get("password_solved", False):
            print("You must solve the password puzzle first.")
            return current_scene

    # Check if the player has a flashlight
    if current_scene == "underground_tunnel" and choice == "1":
        if "flashlight" not in inventory:
            print("You need a flashlight to enter the tunnel.")
            return current_scene

    # Check if the navigation challenge was completed
    if current_scene == "tunnel_challenge" and choice == "1":
        if not flags.get("navigation_solved", False):
            print("You have not found the correct direction.")
            return current_scene
    # Check for the USB drive
    if current_scene == "system_recovery" and choice == "1":
        if "usb_drive" not in inventory:
            print("You need a USB drive to restore the system.")
            return current_scene

    # Check for the campus map
    if current_scene == "tunnel_challenge" and choice == "1":
        if "campus_map" not in inventory:
            print("You need a campus map to navigate the tunnel.")
            return current_scene

    # Check for the emergency key
    if current_scene == "tunnel_escape" and choice == "1":
        if "emergency_key" not in inventory:
            print("You need an emergency key to unlock the exit.")
            return current_scene
    return story[current_scene]["next_scene"][choice]


# Check if the player has reached an ending

def is_ending(current_scene):
    return current_scene in [
        "ending_escape",
        "ending_hero",
        "ending_trapped"
    ]

# Connect NPC interactions to story choices

def handle_story_interaction(current_scene, choice, inventory):
    from content.npcs import (
        talk_to_librarian,
        talk_to_guard,
        talk_to_professor,
        talk_to_technician,
        talk_to_janitor,
        collect_usb_drive,
        collect_emergency_key
    )

    choice = str(choice)

    if current_scene == "library":
        talk_to_librarian("1", inventory)

    elif current_scene == "security_office":
        talk_to_guard(choice, inventory)

    elif current_scene == "professor_office":
        talk_to_professor(choice, inventory)

    elif current_scene == "computer_lab":
        if talk_to_technician(choice):
            collect_usb_drive(inventory)

    elif current_scene == "underground_tunnel":
        if talk_to_janitor(choice, inventory):
            collect_emergency_key(inventory)
