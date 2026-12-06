# for da contact inner class
# Hyrall Sevilla
class Contact:
    def __init__(self, name, phonenumber, address, zipcode, dateadded):
        self.name = name
        self.phonenumber = phonenumber
        self.address = address
        self.zipcode = zipcode
        self.dateadded = dateadded

    def __str__(self):
        return (f"Name: {self.name}\n"
                f"Phone Number: {self.phonenumber}\n"
                f"Address: {self.address}\n"
                f"ZIP Code: {self.zipcode}\n"
                f"Date Added: {self.dateadded}")
