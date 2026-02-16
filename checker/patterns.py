import re

def has_repeated_chars(password: str) -> bool:
    return bool(re.search(r"(.)\1{2,}", password))

def has_sequential_chars(password: str) -> bool:
    sequences = ["abcdefghijklmnopqrstuvwxyz",
                 "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                 "0123456789"]

    for seq in sequences:
        for i in range(len(seq) - 2):
            if seq[i:i+3] in password:
                return True
    return False
