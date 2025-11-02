#5. Read a .csv file and print each row. Handle file not found and other parsing errors if needed

import csv
filename =  input("Enter the CSV file name (with .csv extension):")

try:
    with open(filename,'r') as file:
        reader = csv.reader(file)
        print("\n Contents of the CSV file:")

        for row in reader:
            print(row)

except FileNotFoundError:
    print("Error: The file does not exist:")
except csv.Error:
    print("Error: The file is not a CSV file.")