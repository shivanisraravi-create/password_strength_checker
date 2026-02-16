def load_common_passwords(filepath="common_passwords.txt"):
    with open(filepath, "r") as f:
        return set(line.strip().lower() for line in f)

def is_common_password(password: str, common_passwords: set) -> bool:
    return password.lower() in common_passwords
