from checker.scorer import score_password

def main():
    password = input("Enter password: ")
    result = score_password(password)

    print("\n--- Password Strength Report ---")
    print(f"Score: {result['score']}/100")
    print(f"Strength: {result['strength']}")
    print(f"Entropy: {result['entropy_bits']} bits")

if __name__ == "__main__":
    main()
