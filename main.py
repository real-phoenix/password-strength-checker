# main.py
from password_checker.checker import analyze_password
from password_checker.utils import print_report

def main():
    print("Password Strength Checker")
    pwd = input("Enter a password to analyze: ")

    report = analyze_password(pwd)
    print_report(report)

if __name__ == "__main__":
    main()
