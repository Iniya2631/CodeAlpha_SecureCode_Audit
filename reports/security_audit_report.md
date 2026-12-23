
# CodeAlpha Secure Code Audit

## 1. Project Overview

**Project Name:** CodeAlpha_SecureCode_Audit  
**Application:** Python User Authentication System  
**Programming Language:** Python  
**Security Tool:** Bandit 1.9.4  
**Database:** SQLite  

## 2. Objective

To perform a secure coding review of a Python application, identify potential security vulnerabilities, analyze their impact, and implement appropriate remediation techniques.

## 3. Tools and Technologies

- Python 3
- SQLite
- Bandit
- Kali Linux
- PBKDF2-HMAC-SHA256
- Git and GitHub

## 4. Initial Security Audit

The initial source code was scanned using Bandit.

Command:

`bandit -r src/ -f txt -o reports/bandit_initial_report.txt`

### Initial Findings

| ID | Vulnerability | Severity | CWE |
|---|---|---|---|
| B105 | Hardcoded Password | Low | CWE-259 |
| B608 | SQL Injection Risk | Medium | CWE-89 |
| B608 | SQL Injection Risk | Medium | CWE-89 |

Total potential findings: 3

## 5. Vulnerability Analysis and Remediation

### 5.1 Hardcoded Password

**Issue:** An administrator password was stored directly in the source code.

**Risk:** Unauthorized access if source code is exposed.

**Remediation:** Removed the hardcoded password.

### 5.2 SQL Injection

**Issue:** SQL statements were constructed using formatted strings containing user input.

**Risk:** Malicious input could alter database queries.

**Remediation:** Replaced dynamic SQL construction with parameterized SQL queries.

### 5.3 Insecure Password Storage

**Issue:** The initial application stored passwords in plaintext.

**Risk:** Password exposure if the database is compromised.

**Remediation:** Implemented salted PBKDF2-HMAC-SHA256 password hashing.

## 6. Additional Security Improvements

- Username input validation.
- Minimum password length validation.
- Secure password comparison using hmac.compare_digest().
- Improved database error handling.
- Parameterized database queries.

## 7. Authentication Testing

| Test | Result |
|---|---|
| User registration | Passed |
| Correct password login | Passed |
| Incorrect password login | Passed |
| SQL injection-style input | Rejected |

Note: The SQL injection-style username was rejected by input validation. Parameterized queries provide an additional protection layer.

## 8. Final Security Scan

Command:

`bandit -r src/ -f txt -o reports/bandit_final_report.txt`

Final results:

- High severity: 0
- Medium severity: 0
- Low severity: 0
- Total findings: 0

Bandit reported: No issues identified.

## 9. Security Recommendations

- Use secure password hashing algorithms.
- Never hardcode credentials.
- Always use parameterized SQL queries.
- Validate and sanitize user input appropriately.
- Keep dependencies updated.
- Implement login rate limiting.
- Use secure session management.
- Perform regular security assessments.

## 10. Conclusion

The Python User Authentication System underwent a secure coding review using Bandit and manual inspection.

Three potential security findings were identified during the initial scan. The application was updated with parameterized SQL queries, salted password hashing, input validation, and improved error handling.

The final Bandit scan reported zero findings.

This project demonstrates practical application security testing, vulnerability identification, and secure coding remediation.
