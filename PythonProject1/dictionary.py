#4. Create a dictionary with a person's name and contact info for a small company, take the input from a user to search for a user using their name, return the number (example user will search for 'Ram' and if user exists, their phone number is returned)

contact={
    "Aditya Sharma":"9851012345",
    "Geet":"9841012345",
    "Anshuman":"9745012345",
    "Aditya Kashyap":"9851102345"
}

name=input("Enter the name to search:").lower()
if name in contact:
    print(f"{name}'s contact number is {contact[name]}")
else:
    print("Sorry, no contact number found")