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
