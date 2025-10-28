#3. Input a sentence or a paragraph from user and extract how many unique words are used and display the count

input_string=input("Enter a sentence:").lower()
unique_words=set(input_string.split())
print(unique_words)
print("The number of unique words are:",len(unique_words))