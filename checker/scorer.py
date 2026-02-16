from checker.entropy import calculate_entropy
from checker.patterns import has_repeated_chars, has_sequential_chars
from checker.dictionary import load_common_passwords, is_common_password

common_passwords = load_common_passwords()

def score_password(password: str):
    score = 0

    # Entropy contribution (max 60)
    entropy = calculate_entropy(password)
    entropy_score = min(entropy, 60)
    score += entropy_score

    # Length bonus
    if len(password) >= 12:
        score += 10
    if len(password) >= 16:
        score += 10

    # Pattern penalties
    if has_repeated_chars(password):
        score -= 15
    if has_sequential_chars(password):
        score -= 15

    # Dictionary penalty
    if is_common_password(password, common_passwords):
        score -= 30

    # Clamp score
    score = max(0, min(100, score))

    # Strength label
    if score <= 30:
        strength = "Weak"
    elif score <= 60:
        strength = "Moderate"
    elif score <= 80:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return {
        "score": score,
        "strength": strength,
        "entropy_bits": round(entropy, 2)
    }
