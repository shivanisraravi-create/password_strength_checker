import math
import string

def calculate_entropy(password: str) -> float:
    length = len(password)

    char_set = 0

    if any(c.islower() for c in password):
        char_set += 26
    if any(c.isupper() for c in password):
        char_set += 26
    if any(c.isdigit() for c in password):
        char_set += 10
    if any(c in string.punctuation for c in password):
        char_set += len(string.punctuation)

    if char_set == 0:
        return 0

    entropy = length * math.log2(char_set)
    return entropy
