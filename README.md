# CYSE-Group-Project-
This will truly be the game of all time

TEAM MEMBERS:

- Timothy Spry & Ruchika Edla: Core Engine + Integration
- Vishrutha Malla: Story + Gameplay Systems
- Hakar Sindi: Challenges + Cybersecurity

How to run the code:
 Make sure that the files are set up in this way, then run main.py:
  - escape_university
    - engine
      - game_engine.py
      - state.py
    - content
      - npcs.py
      - story.py
    - security
      - save_load.py
      - security.py
    - main.py
    - README.md
    - savegame.json  

Story:
  - 3 Paths
    1. Security Office Path: The player visits the security office, learns about the lockdown from the guard, and visits the professor's office to obtain a keycard. The keycard allows the player to unlock the emergency exit.
    2. Computer Lab Path: The player visits the computer lab, talks to the IT technician, collects a USB drive, and solves a password challenge. They can then restore the university's security system and unlock the campus doors.
    3. Underground Tunnel Path: The player discovers an underground tunnel, collects helpful items from the librarian and janitor, and completes a security challenge to find a way out through the tunnel.
  - Endings
    1. Successful Escape: The player obtains the required keycard or completes the tunnel route and successfully escapes the university.
    2. Campus Hero: The player restores the university's security system, unlocking the campus doors and allowing everyone to escape safely.
    3. Trapped Inside: The player chooses to wait for help in the underground tunnel instead of continuing toward an exit.
  - Locations
    1. University Library: The starting location. The player discovers that the university has entered lockdown and can interact with the librarian to obtain a campus map.
    2. Security Office: The player meets the security guard and learns about the failed security system and the professor's spare keycard.
    3. Professor's Office: The player can speak with the professor and obtain a keycard needed for the emergency exit.
    4. Computer Lab: The player meets the IT technician, collects a USB drive, and gains access to the password challenge.
    5. Underground Tunnel: The player meets the janitor, collects a flashlight and emergency key, and attempts to navigate the tunnel security challenge.
  - NPCs
    -  Librarian, University Library: Offers the player a campus map, which is needed for the underground tunnel route.
    -  Security Guard, Security Office: Explains that the security system is down and provides information about the professor's spare keycard. Gives the player a signal jammer as well.
    -  Professor, Professor's Office: Gives the player a keycard when asked for help.
    -  IT Technician, Computer Lab: Provides information about restoring the security system and helps introduce the password challenge.
    -  Janitor, Underground Tunnel: Gives the player a flashlight and an emergency key to help with the tunnel route.
  - 6 Items
    - Keycard: Unlocks the emergency exit on the security office path.
    - USB Drive: Required to restore the university's security system.
    - Flashlight: Helps the player navigate the dark underground tunnel.
    - Campus Map: Required to successfully navigate the underground tunnel challenge.
    - Emergency Key: Intended to unlock the blocked exit at the end of the underground tunnel.
    - Signal Jammer: Intended to trick the sensors and get past them at the start of the underground tunnel.
  - Challenges
    1. Computer Lab Password Challenge
      -  Location: Computer Lab / Password Challenge.
      -  Objective: Decode the encrypted word displayed on the terminal. The player must identify the original word by reversing a Caesar cipher shift of three letters.
      -  Success: Entering the correct answer, ACCESS, allows the player to restore the security system, provided they also have the USB drive.
      -  Failure: Incorrect answers are recorded in the audit log. The player can retry, but the terminal locks after three unsuccessful attempts.
    2. Underground Tunnel Security Challenge
      - Location: Underground Tunnel / Tunnel Challenge.
      - Objective: Navigate a security sensor sweep by choosing one of three approaches:
        - Use a Signal Jammer.
        - Move carefully using information learned in the computer lab.
        - Attempt to sprint past the checkpoint.
      - Success: The player passes the security sweep and can continue toward the tunnel exit, provided they also have the campus map.
      - Failure: The security system detects the player, and the attempt is recorded in the audit log. The player must try again.

How the Cyber Pack Works:


MEMBER COUNT: 4
