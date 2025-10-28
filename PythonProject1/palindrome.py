#2. Get input from user and check if it is palindrome
word=input("Enter Any Word:").lower()
reverse_word=(word[::-1])
if reverse_word==word:
    print(f"\'{word}\' is a palindrome")
else:
    print(f"\'{word}\' is not a palindrome")
