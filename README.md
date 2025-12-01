# 🔐 Password Strength Checker (CLI)

A powerful and beginner-friendly **Command Line Password Analyzer**
built in Python.\
This tool evaluates password strength using real security techniques,
including entropy calculation, character diversity checks, repetition
detection, local common-password blacklist, and **HIBP API breach
detection**.

## 🚀 How to Run

1.  Clone or download the project.
2.  Ensure Python 3 is installed.
3.  Run the CLI:

``` bash
python3 main.py
```

## 🧪 Example Output

    Password            : *********
    Length              : 9
    Entropy             : 60.39
    Score               : 5
    Strength            : Very Strong
    Flags               : None
    Suggestions         : None

## 📁 Project Structure

    password_checker/
    ├── password_checker/
    │   ├── __init__.py
    │   ├── checker.py
    │   ├── utils.py
    │   ├── breaches.py
    │   ├── common_passwords.txt
    ├── main.py
    └── README.md

## 🛠 Tech Stack

-   Python 3
-   requests (for HIBP API)
-   Modular architecture
-   CLI-based interface

## 📝 Output Explanation

When you enter a password, the tool generates a detailed report.\
Here is what each field means:

------------------------------------------------------------------------

### 🔑 Password

Displayed as asterisks for security.

------------------------------------------------------------------------

### 📏 Length

Length categories: - \< 6 → very weak\
- 6--8 → weak\
- 8--12 → strong\
- \> 12 → very strong

------------------------------------------------------------------------

### 🧮 Entropy

Entropy measures password unpredictability in bits.

Ranges: - \< 28 bits → very weak\
- 28--35 bits → weak\
- 36--59 bits → moderate\
- 60--99 bits → strong\
- 100+ bits → very strong

------------------------------------------------------------------------

### 📊 Score

Score is based on: - length\
- character diversity\
- patterns\
- common-password match\
- breach detection

------------------------------------------------------------------------

### 💪 Strength

Final overall classification: Very Weak / Weak / Moderate / Strong /
Very Strong

------------------------------------------------------------------------

### 🚨 Flags

Critical alerts: - Local common-password match\
- Found in real data breaches\
- None

------------------------------------------------------------------------

### 💡 Suggestions

Human-friendly security recommendations.

------------------------------------------------------------------------

### 📘 Example With Interpretation

    Password     : *********
    Length       : 9
    Entropy      : 60.39
    Score        : 5
    Strength     : Very Strong
    Flags        : None
    Suggestions  : None

Interpretation: - Length 9 → good\
- Entropy 60.39 → strong\
- Score 5 → passed checks\
- No flags → safe\
- No suggestions → solid password
