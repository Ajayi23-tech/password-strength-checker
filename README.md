# Password Strength Checker

A Python-based password strength checker developed as a cybersecurity internship project.

## Project Overview

This project analyzes a user-provided password and evaluates its basic strength based on:

- Minimum password length
- Uppercase characters
- Digits
- Symbols and punctuation
- Commonly used passwords

The application also uses hidden terminal input so that the password is not visibly echoed while being entered.

## Features

- Minimum length validation
- Common-password detection
- Uppercase character detection
- Digit detection
- Unicode-aware symbol and punctuation detection
- Additive password scoring
- Weak / Medium / Strong classification
- Hidden password input using Python's `getpass`
- Linear-time character analysis

## How It Works

The checker follows a simple validation pipeline:

1. The user enters a password.
2. The password is checked against the minimum length requirement.
3. The password is checked against a small set of commonly used passwords.
4. Each character is analyzed.
5. The program detects uppercase characters, digits, and symbols/punctuation.
6. A security score is calculated.
7. The password is classified as Weak, Medium, or Strong.

## Scoring

The password receives:

- 1 point for satisfying the minimum length requirement
- 1 point if it contains an uppercase character
- 1 point if it contains a digit
- 1 point if it contains a symbol or punctuation character

| Score | Classification |
|---|---|
| 1 | Weak |
| 2–3 | Medium |
| 4 | Strong |

## Security Considerations

The project incorporates several basic secure-design principles:

### Hidden Password Input

Python's `getpass` module is used so the password is not visibly echoed in the terminal.

### Unicode-Aware Character Detection

The application uses Python's `unicodedata` module to classify characters rather than relying only on a fixed ASCII symbol list.

### Common Password Detection

Passwords are normalized to lowercase before being checked against the common-password set. This prevents simple capitalization changes from bypassing the check.

For example:

```text
password
Password
PASSWORD
PASSword