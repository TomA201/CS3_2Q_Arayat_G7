from Aquino import Phonebook
from Sevilla import Contact

Phonebook = Phonebook()

x = 1
while x > 0:
    action = input("What would you like to do? (Add , Get, Get all, Remove(If Get all is the action, do not put a space between the two words): ")
    if action.lower() == "add":
        name = input("Enter Contact Name: ")
        phonenumber = input("Enter Contact Phone Number: ")
        address = input("Enter Contact Address: ")
        zipcode = input("Enter Contact ZIP Code: ")
        dateadded = input("Enter Date Today: ")
        addedcontact = Contact(name,phonenumber,address,zipcode,dateadded)
        Phonebook.add(addedcontact)
        print(f"Contact {name} has been added to your phonebook")
        Phonebook.count()
        print("")

    elif action.lower() == "get":
        nametobesearched = input("What is the name of the contact you are looking for?: ")
        Phonebook.getByContactName(nametobesearched)
        Phonebook.count()
        print("")

    elif action.lower() == "getall":
        Phonebook.getAll()
        Phonebook.count()
        print("")

    elif action.lower() == "remove":
        nametobesearched = input("What is the name of the contact you are going to remove?: ")
        Phonebook.removeByContactName(nametobesearched)
        Phonebook.count()
        print("")

    else:
        newaction = input("You may have put an invalid input or you have finished your action would you like to do another action?")
        if newaction.lower() == "yes":
            x = 1
        if newaction.lower() == "no":
            x = 0
