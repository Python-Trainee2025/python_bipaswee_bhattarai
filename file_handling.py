#3. Read a text file and count the number of words in it. Handle the case where the file might not exist.
try:
    summaryfile=input("Enter a filename:")

    with open(summaryfile,'w') as file:
        file.write("Marianne had the sense that her real life was happening somewhere very far away, happening without her, and she didn't know if she would ever find out where it was and become a part of it.")

    with open(summaryfile,'r') as file:
        text=file.read()

    words=text.split()
    print("The number of words are:",len(words))

except FileNotFoundError:
    print("File does not exist")