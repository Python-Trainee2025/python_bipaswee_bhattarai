#1. Take input from user for two words, and check if they are anagrams (anagram example: listen and silent -> both contain the same number and set of alphabets)
word1=input("Enter First Word:").upper()
word2= input("Enter Second Word:").upper()

if sorted(word1) == sorted(word2):
    print(f"\'{word1}\' and \'{word2}\' are anagrams")
else:
    print(f"\'{word1}\' and \'{word2}\' are not anagrams")




