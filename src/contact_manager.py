import json
import os

class ContactManager:
    """
    A class to manage contacts: add, view, search, update, delete, and save/load.
    """

    def __init__(self, filename='data/contacts.json'):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        """Loads contacts from the JSON file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    self.contacts = json.load(file)
            except (json.JSONDecodeError, IOError):
                self.contacts = []
        else:
            self.contacts = []

    def save_contacts(self):
        """Saves the current list of contacts to the JSON file."""
        try:
            with open(self.filename, 'w') as file:
                json.dump(self.contacts, file, indent=4)
        except IOError as e:
            print(f"Error saving contacts: {e}")

    def add_contact(self, name, phone, email, address):
        """Adds a new contact."""
        contact = {
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        }
        self.contacts.append(contact)
        self.save_contacts()
        print(f"Contact '{name}' added successfully.")

    def get_contacts(self):
        """Returns the list of all contacts."""
        return self.contacts

    def search_contacts(self, query):
        """Searches for contacts by name or phone number."""
        results = []
        query = query.lower()
        for contact in self.contacts:
            if query in contact['name'].lower() or query in contact['phone']:
                results.append(contact)
        return results

    def update_contact(self, index, name, phone, email, address):
        """Updates an existing contact."""
        if 0 <= index < len(self.contacts):
            self.contacts[index] = {
                "name": name,
                "phone": phone,
                "email": email,
                "address": address
            }
            self.save_contacts()
            print("Contact updated successfully.")
            return True
        else:
            print("Invalid contact index.")
            return False

    def delete_contact(self, index):
        """Deletes a contact."""
        if 0 <= index < len(self.contacts):
            removed = self.contacts.pop(index)
            self.save_contacts()
            print(f"Contact '{removed['name']}' deleted.")
            return True
        else:
            print("Invalid contact index.")
            return False
