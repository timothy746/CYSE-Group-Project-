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
