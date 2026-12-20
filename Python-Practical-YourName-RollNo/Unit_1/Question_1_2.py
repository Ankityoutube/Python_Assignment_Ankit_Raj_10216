# Name: Ankit Raj
# ERP: RU-25-10216
# Unit: 1
# Question Number: 1.2

import re


def mask_sensitive_text(text):
    masked = text
    email_pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    phone_pattern = r"\b\d{10}\b"

    def mask_email(match):
        email = match.group()
        name, domain = email.split("@", 1)
        return (name[:1] + "***@" + domain) if name else "***@" + domain

    masked = re.sub(email_pattern, mask_email, masked)
    masked = re.sub(phone_pattern, lambda match: match.group()[:2] + "******" + match.group()[-2:], masked)
    return masked


def password_audit(password):
    rules = {
        "At least 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a special symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "Contains no spaces": not any(c.isspace() for c in password)
    }
    return rules


paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

uppercase = sum(char.isupper() for char in paragraph)
lowercase = sum(char.islower() for char in paragraph)
digits = sum(char.isdigit() for char in paragraph)
spaces = sum(char.isspace() for char in paragraph)
special = sum(not char.isalnum() and not char.isspace() for char in paragraph)

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase characters:", uppercase)
print("Lowercase characters:", lowercase)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

palindrome_words = [word for word in words if len(word) > 1 and word.lower() == word.lower()[::-1]]
print("Palindrome words:", palindrome_words if palindrome_words else "None")
print("Reversed words:", [word[::-1] for word in words])
print("Masked preview:", mask_sensitive_text(paragraph))

print("\n--- PASSWORD POLICY AUDIT ---")
rules = password_audit(password)
for rule, passed in rules.items():
    print(f"{rule}: {'PASS' if passed else 'FAIL'}")
score = sum(rules.values())
print(f"Password strength: {score}/5")
