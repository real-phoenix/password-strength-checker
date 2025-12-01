# password_checker/utils.py
def load_common_passwords():
    with open("password_checker/common_passwords.txt") as f:
        return set(p.strip() for p in f.readlines())

def print_report(report):
    print("\n Password Analysis Report")
    print("-" * 40)
    for key, value in report.items():
        print(f"{key:20}: {value}")
    print("-" * 40)
