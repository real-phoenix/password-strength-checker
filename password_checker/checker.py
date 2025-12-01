import math
import re
from password_checker.utils import load_common_passwords
from password_checker.breaches import check_pwned

COMMON = load_common_passwords()

def calculate_entropy(password):
    charset = 0

    if re.search(r"[a-z]", password):
        charset += 26
    if re.search(r"[A-Z]", password):
        charset += 26
    if re.search(r"[0-9]", password):
        charset += 10
    if re.search(r"[^a-zA-Z0-9]", password):
        charset += 32

    if charset == 0:
        return 0

    return round(len(password) * math.log2(charset), 2)


def analyze_password(password: str):
    length = len(password)
    entropy = calculate_entropy(password)

    score = 0
    suggestions = []
    flags = []  # NEW — indicates severe issues

    # --------------------------
    # LENGTH CHECK
    # --------------------------
    if length < 6:
        suggestions.append("Increase length — minimum 8 recommended.")
    elif length < 8:
        suggestions.append("Password is short; consider at least 12 characters.")
        score += 1
    else:
        score += 2

    # --------------------------
    # CHARACTER DIVERSITY CHECK
    # --------------------------
    if re.search(r"[a-z]", password): score += 1
    else: suggestions.append("Add lowercase letters.")

    if re.search(r"[A-Z]", password): score += 1
    else: suggestions.append("Add uppercase letters.")

    if re.search(r"[0-9]", password): score += 1
    else: suggestions.append("Add digits.")

    if re.search(r"[^a-zA-Z0-9]", password): score += 1
    else: suggestions.append("Add special characters.")

    # --------------------------
    # LOCAL COMMON PASSWORD CHECK
    # --------------------------
    if password.lower() in COMMON:
        flags.append("Local common-password match.")
        suggestions.append("This password is extremely common. Change immediately.")
        score = min(score, 1)

    # --------------------------
    # REPEATED PATTERNS
    # --------------------------
    if re.match(r"(.)\1{3,}", password):
        suggestions.append("Avoid repeating characters (e.g., 'aaaa').")
        score -= 1

    # --------------------------
    # API BREACH CHECK (HIBP)
    # --------------------------
    try:
        if check_pwned(password):
            flags.append("Found in real data breaches (HIBP).")
            suggestions.append("This password appears in leaked databases. Change now.")
            score = 0  # override — this is critical
    except Exception:
        pass  # API unreachable → skip silently

    # --------------------------
    # FINAL STRENGTH LABEL
    # --------------------------
    if score <= 1:
        strength = "Very Weak"
    elif score == 2:
        strength = "Weak"
    elif score == 3:
        strength = "Moderate"
    elif score == 4:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return {
        "Password": "*" * len(password),
        "Length": length,
        "Entropy": entropy,
        "Score": score,
        "Strength": strength,
        "Flags (If any issues)": flags if flags else ["None"],
        "Suggestions": " | ".join(suggestions) if suggestions else "None",
    }
