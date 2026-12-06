class Phonebook:
    contactlist = []

    def add(self):
        name = input("Enter Contact Name: ")
        phonenumber = input("Enter Contact Phone Number: ")
        address = input("Enter Contact Address: ")
        zipcode = input("Enter Contact ZIP Code: ")
        dateadded = input("Enter Date Today: ")
        addedcontact = Contact(name,phonenumber,address,zipcode,dateadded)
        self.contactlist.append(addedcontact)
        print("Contact {name} has been added.")

    def getByContactName(self):
        name = input("What is the name of the Contact?")
        for i in self.contactlist:
            if i.name == name:
                print(i)
            elif i not in self.contactlist:
                print("This contact is not in your phonebook")

    def getAll(self):
        for i in self.contactlist:
            print(i)
            print("")

    def removeByContactName(self):
        name = input("What is the name of the Contact?")
        for i in self.contactlist:
            if i.name == name:
               self.contactlist.remove(i)
               print(f"Contact {name} has been removed.")
            elif i not in self.contactlist:
                print("This contact is not in your phonebook")

    def count(self):
        print("Contacts in Phonebook: " + str(len(self.contactlist)))
