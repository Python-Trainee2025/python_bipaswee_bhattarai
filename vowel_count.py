#2. Accept a word/sentence from the user and count how many vowels (a, e, i, o, u) are present in it.

sentence=input("Enter a sentence: ").lower()
vowel_count=0

for char in sentence:
    if char in 'aeiou':
        vowel_count+=1

print("The number of vowels are:",vowel_count)

