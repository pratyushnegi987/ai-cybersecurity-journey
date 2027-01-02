import json


ai_text = '''
{
    "name": "SQL Injection",
    "summary": "Unsafe input can affect database queries.",
    "impact": "Sensitive data may be exposed or modified.",
    "prevention": [
        "Use parameterized queries",
        "Validate input",
        "Use least privilege"
    ]
}
'''


analysis = json.loads(ai_text)


print("\n=== CYBERGUARD ANALYSIS ===")

print(f"\nVulnerability: {analysis['name']}")

print(f"Summary: {analysis['summary']}")

print(f"Impact: {analysis['impact']}")


print("\nPrevention:")

for method in analysis["prevention"]:
    print(f"- {method}")
