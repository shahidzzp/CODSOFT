# Secure Code Assessment

## Objective
Analyze a Python login application to identify common security vulnerabilities and recommend secure coding practices.

## Vulnerabilities Identified
- Hardcoded Credentials
- Plain Text Password
- No Input Validation
- Unlimited Login Attempts
- No Multi-Factor Authentication

## Recommendations
- Store credentials securely.
- Hash passwords using bcrypt or Argon2.
- Validate all user inputs.
- Implement account lockout after repeated failures.
- Enable Multi-Factor Authentication (MFA).

## Technologies Used
- Python