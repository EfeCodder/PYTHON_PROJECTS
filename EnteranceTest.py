import time

REGISTERED_USERNAME = "EfeCodder"
REGISTERED_PASSWORD = "1234"
MAX_ATTEMPTS = 3

def typewriter(text, delay=0.05, newline=True):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    if newline:
        print()

def tw_input(prompt, delay=0.05):
    typewriter(prompt, delay=delay, newline=False)
    return input()

entered_username = tw_input("Please Enter Your Name: ").strip().lower()

if entered_username == REGISTERED_USERNAME.strip().lower():
    login_succesful = False

    for attempt in range(1, MAX_ATTEMPTS + 1):
        entered_password = tw_input(f"Enter Password ({attempt}/{MAX_ATTEMPTS}): ").strip()

        if entered_password == REGISTERED_PASSWORD:
            login_succesful = True
            break
        else:
            remaining = MAX_ATTEMPTS - attempt
            if remaining > 0:
                typewriter(f"Wrong password. {remaining} attempts left.")
            else:
                typewriter("Wrong password. No attempts left.")

    if login_succesful:
        while True:
            choice = tw_input(f"Welcome {REGISTERED_USERNAME}, would you like to continue? (Yes/No): ").strip().lower()

            if choice in ("yes", "y"):
                typewriter("System needs to start before continuing.")
                time.sleep(3)
                typewriter(f"System has been started! Welcome again {REGISTERED_USERNAME}...")
                break
            elif choice in ("no", "n"):
                typewriter("OK, system will be closed in a few seconds...")
                time.sleep(3)
                typewriter(f"System has been closed {REGISTERED_USERNAME}, see you soon!")
                break
            else:
                typewriter("Please enter Yes or No.")
    else:
        typewriter("Access denied. Too many failed attempts.")
else:
    typewriter("User not found.")

typewriter("\nPress enter to exit...", newline=False)
input()