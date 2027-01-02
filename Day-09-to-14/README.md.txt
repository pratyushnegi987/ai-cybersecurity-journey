# 🛡️ Days 09–14 — CyberGuard Report System

## 🎯 Project Goal

During Days 09–14 of my Python and AI + Cybersecurity learning journey, I expanded my basic vulnerability scanner into a structured vulnerability reporting system.

The goal of this project was to combine several Python fundamentals into one practical cybersecurity program.

## 💻 What CyberGuard Does

CyberGuard allows the user to:

1. Enter multiple vulnerabilities.
2. Give each vulnerability a risk score from 0–10.
3. Automatically classify its severity.
4. Mark whether the vulnerability has been confirmed.
5. Store each vulnerability as structured data.
6. Save the complete report into a JSON file.
7. Display confirmed Critical vulnerabilities separately.

## 🚨 Severity Classification

| Score | Severity |
|---|---|
| 9–10 | Critical |
| 7–8.9 | High |
| 4–6.9 | Medium |
| Below 4 | Low |

## 🧠 Python Concepts Practiced

This project helped me practice:

- `if`, `elif`, and `else`
- `and` / `or`
- `for` loops
- `while` concepts
- Functions
- Parameters
- `return`
- Lists
- Dictionaries
- Boolean values
- `.append()`
- `.strip()`
- `.lower()`
- `continue`
- JSON
- File handling
- Structured data

## 🗂️ Data Structure

Each vulnerability is stored as a Python dictionary:

```python
{
    "name": "SQL Injection",
    "score": 9.5,
    "severity": "Critical",
    "confirmed": True
}
```

Multiple vulnerability dictionaries are stored inside a list.

## 💾 JSON Storage

The program permanently saves the collected vulnerability information into:

`vulnerabilities.json`

Example:

```json
[
    {
        "name": "SQL Injection",
        "score": 9.5,
        "severity": "Critical",
        "confirmed": true
    }
]
```

## 🔍 Critical Vulnerability Filtering

CyberGuard checks every stored vulnerability and displays it in the Critical report only when:

- Severity is `Critical`
- AND
- The vulnerability is confirmed.

## 📈 Progress

My previous CyberGuard version mainly classified and counted vulnerability scores.

This version introduces structured data and permanent storage, moving the project closer to a real application.

## 🚀 Future Improvements

Future versions can include:

- Loading previously saved reports
- Updating vulnerabilities
- Deleting vulnerabilities
- Better input validation
- API integration
- AI-generated vulnerability explanations
- RAG-based security knowledge
- Automated report generation

## 🎓 Key Takeaway

This project helped me understand an important application pattern:

**Input → Validate → Process → Structure → Store → Filter → Report**

My long-term goal is to continue developing CyberGuard while learning how AI can be applied to practical cybersecurity problems.