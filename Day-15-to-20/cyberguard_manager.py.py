import json


# -----------------------------
# CLASSIFY VULNERABILITY
# -----------------------------

def classify_score(score):

    if score >= 9:
        return "Critical"

    elif score >= 7:
        return "High"

    elif score >= 4:
        return "Medium"

    else:
        return "Low"


# -----------------------------
# LOAD EXISTING DATA
# -----------------------------

def load_vulnerabilities():

    try:

        with open("vulnerabilities.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:

        return []


# -----------------------------
# SAVE DATA
# -----------------------------

def save_vulnerabilities(vulnerabilities):

    with open("vulnerabilities.json", "w") as file:

        json.dump(
            vulnerabilities,
            file,
            indent=4
        )


# -----------------------------
# ADD VULNERABILITY
# -----------------------------

def add_vulnerability(vulnerabilities):

    print("\n=== ADD VULNERABILITY ===")

    name = input("Vulnerability name: ")

    score = float(input("Risk score (0-10): "))

    if score < 0 or score > 10:
        print("Invalid score")
        return

    severity = classify_score(score)

    confirmed_input = input(
        "Confirmed? yes/no: "
    ).strip().lower()

    confirmed = confirmed_input == "yes"

    vulnerability = {
        "name": name,
        "score": score,
        "severity": severity,
        "confirmed": confirmed
    }

    vulnerabilities.append(vulnerability)

    print("Vulnerability added successfully.")


# -----------------------------
# VIEW ALL
# -----------------------------

def view_all(vulnerabilities):

    print("\n=== ALL VULNERABILITIES ===")

    if len(vulnerabilities) == 0:
        print("No vulnerabilities found.")
        return

    for vulnerability in vulnerabilities:

        print("--------------------")

        print(
            f'Name: {vulnerability["name"]}'
        )

        print(
            f'Score: {vulnerability["score"]}'
        )

        print(
            f'Severity: {vulnerability["severity"]}'
        )

        print(
            f'Confirmed: {vulnerability["confirmed"]}'
        )


# -----------------------------
# VIEW CRITICAL
# -----------------------------

def view_critical(vulnerabilities):

    print("\n=== CRITICAL VULNERABILITIES ===")

    found = False

    for vulnerability in vulnerabilities:

        if vulnerability["severity"] == "Critical":

            print(
                f'{vulnerability["name"]} - '
                f'{vulnerability["score"]}'
            )

            found = True

    if found == False:
        print("No critical vulnerabilities.")


# -----------------------------
# VIEW CONFIRMED
# -----------------------------

def view_confirmed(vulnerabilities):

    print("\n=== CONFIRMED VULNERABILITIES ===")

    found = False

    for vulnerability in vulnerabilities:

        if vulnerability["confirmed"]:

            print(
                f'{vulnerability["name"]} - '
                f'{vulnerability["severity"]}'
            )

            found = True

    if found == False:
        print("No confirmed vulnerabilities.")


# -----------------------------
# SHOW SUMMARY
# -----------------------------

def show_summary(vulnerabilities):

    critical = 0
    high = 0
    medium = 0
    low = 0

    for vulnerability in vulnerabilities:

        severity = vulnerability["severity"]

        if severity == "Critical":
            critical += 1

        elif severity == "High":
            high += 1

        elif severity == "Medium":
            medium += 1

        else:
            low += 1

    print("\n=== VULNERABILITY SUMMARY ===")

    print(f"Total: {len(vulnerabilities)}")
    print(f"Critical: {critical}")
    print(f"High: {high}")
    print(f"Medium: {medium}")
    print(f"Low: {low}")


# -----------------------------
# START PROGRAM
# -----------------------------

vulnerabilities = load_vulnerabilities()


while True:

    print("\n==============================")
    print("     CYBERGUARD MANAGER")
    print("==============================")

    print("1. Add Vulnerability")
    print("2. View All Vulnerabilities")
    print("3. View Critical Vulnerabilities")
    print("4. View Confirmed Vulnerabilities")
    print("5. Show Summary")
    print("6. Save and Exit")

    choice = input("\nChoose option (1-6): ")


    if choice == "1":

        add_vulnerability(vulnerabilities)


    elif choice == "2":

        view_all(vulnerabilities)


    elif choice == "3":

        view_critical(vulnerabilities)


    elif choice == "4":

        view_confirmed(vulnerabilities)


    elif choice == "5":

        show_summary(vulnerabilities)


    elif choice == "6":

        save_vulnerabilities(vulnerabilities)

        print("\nData saved.")
        print("Exiting CyberGuard...")

        break


    else:

        print("Invalid option.")