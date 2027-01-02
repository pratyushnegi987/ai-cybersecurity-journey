import json


def classify_score(score):

    if score >= 9:
        return "Critical"

    elif score >= 7:
        return "High"

    elif score >= 4:
        return "Medium"

    else:
        return "Low"


vulnerabilities = []

total = int(input("How many vulnerabilities? "))


for number in range(1, total + 1):

    print(f"\nVulnerability #{number}")

    name = input("Name: ")

    score = float(input("Score (0-10): "))

    if score < 0 or score > 10:
        print("Invalid score - skipped")
        continue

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


with open("vulnerabilities.json", "w") as file:

    json.dump(
        vulnerabilities,
        file,
        indent=4
    )


print("\n=== CYBERGUARD REPORT ===")

print(f"Total valid vulnerabilities: {len(vulnerabilities)}")


print("\n🚨 CONFIRMED CRITICAL VULNERABILITIES")

critical_found = False

for vulnerability in vulnerabilities:

    if (
        vulnerability["severity"] == "Critical"
        and vulnerability["confirmed"]
    ):

        print(
            f'- {vulnerability["name"]} '
            f'(Score: {vulnerability["score"]})'
        )

        critical_found = True


if critical_found == False:
    print("No confirmed critical vulnerabilities.")


print("\nReport saved to vulnerabilities.json")