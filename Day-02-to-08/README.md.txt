# 🛡️ Days 2–8 — CyberGuard Vulnerability Scanner

## 🎯 Project Goal

During Days 2–8 of my Python and AI learning journey, I focused on learning the programming fundamentals needed to eventually build AI-powered cybersecurity applications.

To practice these concepts, I created a simple command-line vulnerability scanner.

## 💻 What the Program Does

The CyberGuard Vulnerability Scanner:

1. Asks how many vulnerabilities need to be analyzed.
2. Takes a vulnerability score from 0–10.
3. Validates the entered score.
4. Classifies each vulnerability by severity.
5. Counts vulnerabilities in each severity category.
6. Generates a final scan summary.

## 🚨 Severity Classification

| Score | Severity |
|---|---|
| 9–10 | Critical |
| 7–8.9 | High |
| 4–6.9 | Medium |
| Below 4 | Low |

## 🧠 Python Concepts Practiced

During this project I practiced:

- Variables
- `input()`
- `int()` and `float()`
- `if`
- `elif`
- `else`
- Comparison operators
- Logical operators
- `for` loops
- `range()`
- `continue`
- Counters
- `+=`
- f-strings

## 📊 Example

Input:

```text
How many vulnerabilities? 4

Vulnerability #1
Enter vulnerability score: 9.5

Vulnerability #2
Enter vulnerability score: 7.8

Vulnerability #3
Enter vulnerability score: 5.2

Vulnerability #4
Enter vulnerability score: 2.1
```

Output:

```text
=== SCAN SUMMARY ===

Critical: 1
High: 1
Medium: 1
Low: 1
```

## 🚀 What I Learned

This project helped me understand how loops, conditions, user input, validation, and counters can work together inside one Python application.

It also helped me move from writing individual Python exercises to combining multiple programming concepts into a small cybersecurity project.

## 🔮 Next Step

I plan to continue improving CyberGuard by adding functions, dictionaries, structured data, JSON storage, APIs, and eventually AI capabilities.