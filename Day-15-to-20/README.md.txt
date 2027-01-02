# 🛡️ Days 15–20 — CyberGuard Vulnerability Manager

## 🎯 Project Goal

During Days 15–20 of my Python, AI, and cybersecurity learning journey, I upgraded CyberGuard from a simple vulnerability reporting program into an interactive vulnerability management system.

The main goal was to learn how programs can load previously saved data, perform different operations through a menu, and save updated information permanently.

## 💻 Features

CyberGuard Vulnerability Manager can:

- Add new vulnerabilities
- Automatically classify vulnerability severity
- Mark vulnerabilities as confirmed or unconfirmed
- View all vulnerabilities
- View only Critical vulnerabilities
- View confirmed vulnerabilities
- Generate a vulnerability summary
- Load previously saved vulnerability data
- Save vulnerability data into JSON
- Run continuously using an interactive menu

## 🚨 Severity Classification

| Score | Severity |
|---|---|
| 9–10 | Critical |
| 7–8.9 | High |
| 4–6.9 | Medium |
| Below 4 | Low |

## 🧠 Python Concepts Practiced

This project helped me practice:

- Functions
- Function parameters
- `return`
- Lists
- Dictionaries
- Boolean values
- `for` loops
- `while` loops
- `break`
- Conditional statements
- Counters
- Filtering data
- `try` / `except`
- File handling
- JSON
- `json.load()`
- `json.dump()`

## 📅 Learning Progress

### Day 15 — Loading Data

Learned how to read previously saved JSON data using `json.load()`.

### Day 16 — Interactive Menu

Used a `while` loop to keep CyberGuard running until the user chooses to exit.

### Day 17 — Functions

Separated different CyberGuard operations into reusable functions.

### Day 18 — Filtering

Added features for viewing Critical and confirmed vulnerabilities.

### Day 19 — Statistics

Added vulnerability counters and generated a severity summary.

### Day 20 — CyberGuard Manager

Combined all previous concepts into one interactive vulnerability management application.

## 🗂️ Data Structure

Each vulnerability is stored as a dictionary:

```python
{
    "name": "SQL Injection",
    "score": 9.5,
    "severity": "Critical",
    "confirmed": True
}
```

Multiple vulnerability dictionaries are stored inside a Python list.

## 💾 Persistent Storage

CyberGuard saves vulnerability information to:

`vulnerabilities.json`

When the program starts again, it loads the previously saved information.

This means vulnerability data can survive after the program closes.

## 🖥️ Menu

The program provides an interactive menu:

```text
1. Add Vulnerability
2. View All Vulnerabilities
3. View Critical Vulnerabilities
4. View Confirmed Vulnerabilities
5. Show Summary
6. Save and Exit
```

## 📈 Project Evolution

CyberGuard has progressed from:

**Risk Classification → Vulnerability Scanner → Structured JSON Reports → Vulnerability Manager**

Each version introduces new Python and software-development concepts.

## 🚀 Future Improvements

Future versions can include:

- Search by vulnerability name
- Delete vulnerabilities
- Update vulnerabilities
- CVE information
- API integration
- AI-generated vulnerability explanations
- AI-generated remediation suggestions
- RAG-based cybersecurity knowledge
- Automated security reports

## 🎓 Key Takeaway

The biggest lesson from this stage was understanding how different functions can work together around shared structured data.

The application now follows this pattern:

**Load → Manage → Filter → Analyze → Save**

This brings CyberGuard one step closer to becoming an AI-powered cybersecurity application.