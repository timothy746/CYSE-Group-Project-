# Escape the University
# NPC interactions

def talk_to_guard(choice, inventory):
    print("Guard: The security system is down.")

    if choice == "1":
        print("The professor has a spare keycard.")

        if "Signal Jammer" not in inventory:
            inventory.append("Signal Jammer")
            print("The guard gives you a Signal Jammer!")

        return True
    else:
        print("Stay safe and be careful.")
        return False

def talk_to_professor(choice, inventory):
    print("Professor: I can help you escape.")

    if choice == "1":
        if "keycard" not in inventory:
            inventory.append("keycard")
            print("You received a keycard!")
        return True
    else:
        print("Come back if you need help.")
        return False


def talk_to_technician(choice):
    print("Technician: We need to restore the security system.")

    if choice == "1":
        print("I can help you with the password puzzle.")
        return True
    else:
        print("Let me know when you are ready.")
        return False


def talk_to_janitor(choice, inventory):
    print("Janitor: The underground tunnel is very dark.")

    if choice == "1":
        if "flashlight" not in inventory:
            inventory.append("flashlight")
            print("You received a flashlight!")
        return True
    else:
        print("Be careful if you decide to enter.")
        return False

def talk_to_librarian(choice, inventory):
    print("Librarian: I found a campus map.")

    if choice == "1":
        if "campus_map" not in inventory:
            inventory.append("campus_map")
            print("You received a campus map!")
        return True
    else:
        print("Good luck finding your way out.")
        return False

# Additional items for escape challenges

def collect_usb_drive(inventory):
    if "usb_drive" not in inventory:
        inventory.append("usb_drive")
        print("You collected a USB drive!")


def collect_emergency_key(inventory):
    if "emergency_key" not in inventory:
        inventory.append("emergency_key")
        print("You collected an emergency key!")
