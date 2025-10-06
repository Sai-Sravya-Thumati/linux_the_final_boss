# palindrome_checker.py
# Check if a given string is a palindrome

def is_palindrome(s):
    s = ''.join(filter(str.isalnum, s)).lower()
    return s == s[::-1]

if __name__ == "__main__":
    text = input("Enter text to check: ")
    if is_palindrome(text):
        print("✅ It's a palindrome!")
    else:
        print("❌ Not a palindrome.")
