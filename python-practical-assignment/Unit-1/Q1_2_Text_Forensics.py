
# Q1.2 Text Forensics & Password Policy Auditor

def text_analysis():
    text = input("\nEnter a paragraph: ")

    words = text.split()

    print("\n--- TEXT ANALYSIS ---")
    print("Total Words:", len(words))

    sentences = text.count('.') + text.count('!') + text.count('?')
    print("Total Sentences:", sentences)

    upper = lower = digits = special = spaces = 0

    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1

    print("Uppercase Characters:", upper)
    print("Lowercase Characters:", lower)
    print("Digits:", digits)
    print("Special Characters:", special)
    print("Spaces:", spaces)

    # Palindrome words
    palindrome = []

    for word in words:
        clean = word.strip(".,!?;:").lower()

        if len(clean) > 1 and clean == clean[::-1]:
            palindrome.append(clean)

    print("Palindrome Words:", palindrome)

    # Reverse words
    reversed_words = words[::-1]
    print("Reversed Words:", " ".join(reversed_words))

    # Masked preview
    masked = ""

    for ch in text:
        if ch.isalnum():
            masked += "*"
        else:
            masked += ch

    print("Masked Preview:", masked)


def password_analysis():
    password = input("\nEnter your password: ")

    score = 0

    if len(password) >= 10:
        score += 1

    if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
        score += 1

    if any(ch.isdigit() for ch in password):
        score += 1

    if any(not ch.isalnum() and not ch.isspace() for ch in password):
        score += 1

    if not any(ch.isspace() for ch in password):
        score += 1

    print("\n--- PASSWORD AUDIT ---")
    print("Password Length:", len(password))
    print("Security Score:", score, "/5")

    if score == 5:
        print("Password Status: Strong")
    elif score >= 3:
        print("Password Status: Medium")
    else:
        print("Password Status: Weak")


# Main Menu
while True:
    print("\n========== TEXT FORENSICS ==========")
    print("1. Word and Sentence Count")
    print("2. Character Analysis")
    print("3. Palindrome Words")
    print("4. Reverse Words")
    print("5. Password Analysis")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ").strip()

    if choice == "1":
        text = input("Enter a paragraph: ")
        print("Total Words:", len(text.split()))
        print("Total Sentences:",
              text.count('.') + text.count('!') + text.count('?'))

    elif choice == "2":
        text = input("Enter a paragraph: ")
        upper = lower = digits = special = spaces = 0

        for ch in text:
            if ch.isupper():
                upper += 1
            elif ch.islower():
                lower += 1
            elif ch.isdigit():
                digits += 1
            elif ch.isspace():
                spaces += 1
            else:
                special += 1

        print("Uppercase:", upper)
        print("Lowercase:", lower)
        print("Digits:", digits)
        print("Special Characters:", special)
        print("Spaces:", spaces)

    elif choice == "3":
        text = input("Enter a paragraph: ")
        words = text.split()
        palindrome = []

        for word in words:
            clean = word.strip(".,!?;:").lower()

            if len(clean) > 1 and clean == clean[::-1]:
                palindrome.append(clean)

        print("Palindrome Words:", palindrome)

    elif choice == "4":
        text = input("Enter a paragraph: ")
        words = text.split()
        print("Reversed Words:", " ".join(words[::-1]))

    elif choice == "5":
        password_analysis()

    elif choice == "6":
        print("Thank you! Program Ended.")
        break

    else:
        print("Invalid choice! Please enter a number from 1 to 6.")
