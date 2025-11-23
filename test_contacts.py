from src.contact_manager import ContactManager
import os

def test_contacts():
    print("Testing ContactManager...")
    
    # Ensure clean slate
    if os.path.exists('data/contacts.json'):
        os.remove('data/contacts.json')
    
    manager = ContactManager()
    
    # Test Add
    manager.add_contact("John Doe", "1234567890", "john@example.com", "123 St")
    contacts = manager.get_contacts()
    assert len(contacts) == 1
    assert contacts[0]['name'] == "John Doe"
    print("Add Contact: PASS")
    
    # Test Search
    results = manager.search_contacts("John")
    assert len(results) == 1
    print("Search Contact: PASS")
    
    # Test Update
    manager.update_contact(0, "Jane Doe", "0987654321", "jane@example.com", "456 Ave")
    contacts = manager.get_contacts()
    assert contacts[0]['name'] == "Jane Doe"
    print("Update Contact: PASS")
    
    # Test Delete
    manager.delete_contact(0)
    contacts = manager.get_contacts()
    assert len(contacts) == 0
    print("Delete Contact: PASS")
    
    print("All tests passed!")

if __name__ == "__main__":
    test_contacts()
