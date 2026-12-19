
# Unit 1 - Q1.2
# Text Analysis and Password Checking

text = input("Enter a paragraph: ")

password = input("Enter a password: ")

words = text.split()

print("\n--- TEXT REPORT ---")

# Word count
print("Total words:", len(words))

# Sentence count
sentences = text.count(".") + text.count("!") + text.count("?")
print("Total sentences:", sentences)

# Character counting
upper = 0
lower = 0
digits = 0
spaces = 0
special = 0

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
print("Spaces:", spaces)
print("Special characters:", special)

# Palindrome words
print("\nPalindrome Words:")
for word in words:
    w = word.strip(".,!?").lower()
    if len(w) > 1 and w == w[::-1]:
        print(w)

# Reverse words
print("\nReversed Words:")
for word in words:
    print(word[::-1], end=" ")

# Masked preview
print("\n\nMasked Text:")
print(text[:5] + "***")

# Password checking
score = 0

if len(password) >= 10:
    score += 1

if any(c.islower() for c in password) and any(c.isupper() for c in password):
    score += 1

if any(c.isdigit() for c in password):
    score += 1

if any(not c.isalnum() and not c.isspace() for c in password):
    score += 1

if " " not in password:
    score += 1

print("\nPassword Strength:", score, "/ 5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")
