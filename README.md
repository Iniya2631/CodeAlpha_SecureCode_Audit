
# CodeAlpha Secure Code Audit

A Python-based Secure Coding Review project developed as part of the CodeAlpha Cyber Security Internship.

## Project Overview

This project demonstrates the security auditing of a Python User Authentication System. It identifies common coding vulnerabilities, analyzes security risks, and implements remediation techniques to improve application security.

## Objectives

- Identify security vulnerabilities in Python source code.
- Perform static application security testing (SAST).
- Analyze potential SQL injection vulnerabilities.
- Improve password storage security.
- Apply secure coding practices.
- Document findings and remediation steps.

## Technologies Used

- Python 3
- SQLite
- Bandit 1.9.4
- Kali Linux
- PBKDF2-HMAC-SHA256
- Git and GitHub

## Project Structure

```text
CodeAlpha_SecureCode_Audit/
│
├── src/
│   └── auth_app.py
│
├── reports/
│   ├── security_audit_report.md
│   ├── bandit_initial_report.txt
│   └── bandit_final_report.txt
│
├── screenshots/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Security Vulnerabilities Identified

| Vulnerability | Initial Severity | Remediation |
|---|---|---|
| Hardcoded Password | Low | Removed hardcoded credentials |
| SQL Injection Risk | Medium | Parameterized SQL queries |
| Plaintext Password Storage | Manual review | Salted PBKDF2 hashing |

## Security Improvements

1. Removed hardcoded credentials.
2. Implemented parameterized SQL queries.
3. Applied salted PBKDF2-HMAC-SHA256 password hashing.
4. Added username validation.
5. Added password length validation.
6. Implemented secure password comparison.
7. Improved database error handling.

## Static Analysis Results

**Tool:** Bandit 1.9.4

Initial scan:
- 1 Low severity finding.
- 2 Medium severity findings.

Final scan:
- High: 0
- Medium: 0
- Low: 0

Bandit reported no issues in the final scan.

## Testing

- User registration tested successfully.
- Valid login tested successfully.
- Invalid password rejected.
- SQL injection-style username rejected.

## How to Run

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/CodeAlpha_SecureCode_Audit.git
cd CodeAlpha_SecureCode_Audit
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python3 src/auth_app.py
```

Run the security scan:

```bash
bandit -r src/
```

## Security Report

Detailed findings, analysis, and remediation steps are available in:

`reports/security_audit_report.md`

## Disclaimer

This project is developed for educational and cybersecurity learning purposes. It is a demonstration application and is not intended for production authentication systems.

## Author

Developed as part of the CodeAlpha Cyber Security Internship.
