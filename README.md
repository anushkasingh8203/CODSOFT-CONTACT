# Contact Book Application

A beginner-friendly Contact Book application built with Python. This project allows you to store, manage, and search for contact information using either a Command-Line Interface (CLI) or a Graphical User Interface (GUI).

## Features
- **Add Contacts**: Store name, phone, email, and address.
- **View Contacts**: See a list of all saved contacts.
- **Search**: Find contacts by name or phone number.
- **Update**: Edit existing contact details.
- **Delete**: Remove contacts you no longer need.
- **Auto-Save**: Contacts are automatically saved to `data/contacts.json`.

## Requirements
- Python 3.x installed on your system.
- No external libraries required (uses standard `json`, `os`, and `tkinter`).

## Installation
1. **Clone or Download** this repository.
2. Navigate to the project folder:
   ```bash
   cd contact_book
   ```

## How to Run

### Command-Line Version
Run the following command in your terminal:
```bash
python main_cli.py
```
Follow the on-screen menu to manage your contacts.

### GUI Version
Run the following command to open the graphical interface:
```bash
python main_gui.py
```
Use the input fields and buttons to interact with your contact book.

## Project Structure
```
contact_book/
├── data/
│   └── contacts.json      # Stores your contacts
├── src/
│   ├── __init__.py
│   ├── contact_manager.py # Core logic
│   ├── cli_app.py         # CLI implementation
│   └── gui_app.py         # GUI implementation
├── main_cli.py            # CLI Entry point
├── main_gui.py            # GUI Entry point
└── README.md              # Documentation
```

## Future Improvements
- Add profile pictures for contacts.
- Add categories (Family, Work, Friends).
- Export contacts to CSV.

## License
This project is open-source and free to use.
