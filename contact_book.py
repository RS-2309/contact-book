import json
    
class ContactBook:
    def __init__(self):
        self.contacts = {}

    def __repr__(self):
        if len(self.contacts) == 0:
            return "{}"
        contact_book_show = "\n{"
        itr = 1
        for name in self.contacts:
            contact_book_show += f"\n    {itr}. {name}: {self.contacts[name][0]}, {self.contacts[name][1]}"
            itr += 1
        
        contact_book_show += "\n}"

        return contact_book_show

    def add_contact(self, name, number, email = None):
        self.contacts[name] = [number, email]

    def search(self, name, number = None, email = None):
        if name is not None:
            return f"\n{name}: {self.contacts[name][0]}, {self.contacts[name][1]}" if name in self.contacts else "No results found"

        if number is not None:
            for name in self.contacts:
                if number == self.contacts[name][0]:
                    return f"{name}: {self.contacts[name][0]}, {self.contacts[name][1]}"
            return "No results found"

        if email is not None:
            for name in self.contacts:
                if email == self.contacts[name][1]:
                    return f"{name}: {self.contacts[name][0]}, {self.contacts[name][1]}"
            return "No results found"
        
    def __search(self, number, email = None):
        if number is not None:
            for name in self.contacts:
                if number == self.contacts[name][0]:
                    return name
        
        if email is not None:
            for name in self.contacts:
                if email == self.contacts[name][1]:
                    return name
        
    def edit(self, edit_choice, name, number, email, change):
        if name is not None:
            try:
                if edit_choice == 1:
                    self.contacts[change] = self.contacts.pop(name)
                    return "Contact Info Updated"
            
                elif edit_choice == 2:
                    self.contacts[name][0] = change
                    return "Contact Info Updated"

                elif edit_choice == 3:
                    self.contacts[name][1] = change
                    return "Contact Info Updated"
            
            except KeyError:
                return "Contact not found"

        if number is not None:
            name = self.__search(number)
            if name is None:
                return "Contact not found"
            if edit_choice == 1:
                self.contacts[change] = self.contacts.pop(name)
                return "Contact Info Updated"
            
            elif edit_choice == 2:
                self.contacts[name][0] = change
                return "Contact Info Updated"

            elif edit_choice == 3:
                self.contacts[name][1] = change
                return "Contact Info Updated"
                    
        if email is not None:
            name = self.__search(None, email)
            if name is None:
                return "Contact not found"
            if edit_choice == 1:
                self.contacts[change] = self.contacts.pop(name)
                return "Contact Info Updated"
            
            elif edit_choice == 2:
                self.contacts[name][0] = change
                return "Contact Info Updated"

            elif edit_choice == 3:
                self.contacts[name][1] = change
                return "Contact Info Updated"
            
    def delete(self, name, number = None, email = None):
        if name is not None:
            if name in self.contacts:
                return self.contacts.pop(name)
            return "Contact not found"
        
        if number is not None:
            name = self.__search(number)
            if name is None:
                return "Contact not found"
            return self.contacts.pop(name)
 
        if email is not None:
            name = self.__search(None, email)
            if name is None:
                return "Contact not found"
            return self.contacts.pop(name)
        
    def save(self, filename = "contacts.json"):
        with open(filename, "w") as file:
            json.dump(self.contacts, file, indent=4)

        return "Contacts saved successfully"
    
    def load(self, filename = "contacts.json"):
        try:
            with open(filename, "r") as file:
                self.contacts = json.load(file)

                return "Contacts loaded successfully"
            
        except FileNotFoundError:
            return "No saved contacts were found"