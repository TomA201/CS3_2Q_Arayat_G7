# Thomas Aquino
class Phonebook:
    contactlist = []

    def add(self, addedcontact):
        self.contactlist.append(addedcontact)

    def getByContactName(self, nametobesearched):
        for i in self.contactlist:
            if i.name == nametobesearched:
                print(f"Contact {nametobesearched}'s details: ")
                print(f"Name: {i.name}")
                print(f"Phonenumber: {i.phonenumber}")
                print(f"Address: {i.address}")
                print(f"ZIPCode: {i.zipcode}")
                print(f"Date added: {i.dateadded}")
            elif i not in self.contactlist:
                print("This contact is not in your phonebook")

    def getAll(self):
        for i in self.contactlist:
            print(i)
            print("")

    def removeByContactName(self, nametobesearched):
        for i in self.contactlist:
            if i.name == nametobesearched:
               self.contactlist.remove(i)
               print(f"Contact {nametobesearched} has been removed.")
            elif i not in self.contactlist:
                print("This contact is not in your phonebook")

    def count(self):
        print("Contacts in Phonebook: " + str(len(self.contactlist)))
                

    def count(self):
        print("Contacts in Phonebook: " + str(len(self.contactlist)))
