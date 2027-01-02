# ============================================================
# DAYS 21-25
# CYBERGUARD AI VULNERABILITY ASSISTANT
# ============================================================


# ------------------------------------------------------------
# DAY 21
# FUNCTION TO CLASSIFY VULNERABILITY RISK
# ------------------------------------------------------------

def classify_score(score):

    if score >= 9:
        return "Critical"

    elif score >= 7:
        return "High"

    elif score >= 4:
        return "Medium"

    else:
        return "Low"


# ------------------------------------------------------------
# DAY 22
# FUNCTION TO CREATE A STRUCTURED AI PROMPT
# ------------------------------------------------------------

def create_security_prompt(name, score, severity, confirmed):

    prompt = f"""
ROLE:
You are a cybersecurity instructor.

CONTEXT:
A vulnerability has been discovered during a security assessment.

VULNERABILITY DETAILS:
Name: {name}
Risk Score: {score}
Severity: {severity}
Confirmed: {confirmed}

TASK:
Analyze this vulnerability.

CONSTRAINTS:
Use simple and clear language.
Do not provide unnecessary technical complexity.
Focus on defensive cybersecurity.

OUTPUT:
1. Vulnerability Definition
2. How It Works
3. Potential Impact
4. Defensive Measures
5. Recommended Remediation
"""

    return prompt


# ------------------------------------------------------------
# DAY 23
# CREATE EMPTY LIST
# ------------------------------------------------------------

vulnerabilities = []


print("=" * 45)
print("     CYBERGUARD AI VULNERABILITY ASSISTANT")
print("=" * 45)


# Ask user how many vulnerabilities they want to enter

total = int(
    input("\nHow many vulnerabilities? ")
)


# ------------------------------------------------------------
# DAY 23-24
# COLLECT VULNERABILITY INFORMATION
# ------------------------------------------------------------

for number in range(1, total + 1):

    print(f"\n--- Vulnerability #{number} ---")

    name = input("Vulnerability name: ")

    score = float(
        input("Risk score (0-10): ")
    )


    # Validate score

    if score < 0 or score > 10:

        print("Invalid score - vulnerability skipped.")

        continue


    # Determine severity

    severity = classify_score(score)


    # Ask if vulnerability is confirmed

    confirmed_input = input(
        "Confirmed? yes/no: "
    ).strip().lower()


    # Convert yes/no into Boolean

    confirmed = confirmed_input == "yes"


    # Create vulnerability dictionary

    vulnerability = {

        "name": name,

        "score": score,

        "severity": severity,

        "confirmed": confirmed
    }


    # Add vulnerability to list

    vulnerabilities.append(vulnerability)


    print(f"Severity: {severity}")

    print("Vulnerability added.")


# ------------------------------------------------------------
# DAY 24
# DISPLAY VULNERABILITY SUMMARY
# ------------------------------------------------------------

print("\n" + "=" * 45)

print("          VULNERABILITY SUMMARY")

print("=" * 45)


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


print(f"\nTotal vulnerabilities: {len(vulnerabilities)}")

print(f"Critical: {critical}")

print(f"High: {high}")

print(f"Medium: {medium}")

print(f"Low: {low}")


# ------------------------------------------------------------
# DAY 25
# GENERATE AI PROMPTS
# ------------------------------------------------------------

print("\n" + "=" * 45)

print("          AI SECURITY ANALYSIS")

print("=" * 45)


for vulnerability in vulnerabilities:


    # Only create AI analysis for confirmed vulnerabilities

    if vulnerability["confirmed"]:


        prompt = create_security_prompt(

            vulnerability["name"],

            vulnerability["score"],

            vulnerability["severity"],

            vulnerability["confirmed"]
        )


        print(
            f'\nAI Prompt for: '
            f'{vulnerability["name"]}'
        )


        print("-" * 45)


        print(prompt)


        print("-" * 45)


# ------------------------------------------------------------
# FINAL MESSAGE
# ------------------------------------------------------------

print("\nCyberGuard analysis completed.")

print(
    "Next step: Send these prompts "
    "to an LLM using an API."
)