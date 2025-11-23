import tkinter as tk
from tkinter import messagebox, simpledialog
from src.contact_manager import ContactManager

class ContactApp:
    def __init__(self, root):
        self.manager = ContactManager()
        self.root = root
        self.root.title("Contact Book")
        self.root.geometry("500x500")

        # Title
        tk.Label(root, text="My Contacts", font=("Arial", 18, "bold")).pack(pady=10)

        # Input Frame
        input_frame = tk.Frame(root)
        input_frame.pack(pady=5)

        tk.Label(input_frame, text="Name:").grid(row=0, column=0)
        self.entry_name = tk.Entry(input_frame)
        self.entry_name.grid(row=0, column=1)

        tk.Label(input_frame, text="Phone:").grid(row=1, column=0)
        self.entry_phone = tk.Entry(input_frame)
        self.entry_phone.grid(row=1, column=1)

        tk.Label(input_frame, text="Email:").grid(row=2, column=0)
        self.entry_email = tk.Entry(input_frame)
        self.entry_email.grid(row=2, column=1)

        tk.Label(input_frame, text="Address:").grid(row=3, column=0)
        self.entry_address = tk.Entry(input_frame)
        self.entry_address.grid(row=3, column=1)

        # Add Button
        tk.Button(root, text="Add Contact", command=self.add_contact, bg="green", fg="white").pack(pady=10)

        # Listbox
        self.contact_listbox = tk.Listbox(root, width=50, height=10)
        self.contact_listbox.pack(pady=5)
        self.contact_listbox.bind('<<ListboxSelect>>', self.on_select)

        # Action Buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Delete", command=self.delete_contact, bg="red", fg="white").grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Update", command=self.update_contact, bg="orange", fg="white").grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Clear Fields", command=self.clear_entries).grid(row=0, column=2, padx=5)

        self.refresh_list()

    def refresh_list(self):
        self.contact_listbox.delete(0, tk.END)
        for contact in self.manager.get_contacts():
            self.contact_listbox.insert(tk.END, f"{contact['name']} - {contact['phone']}")

    def clear_entries(self):
        self.entry_name.delete(0, tk.END)
        self.entry_phone.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.entry_address.delete(0, tk.END)

    def add_contact(self):
        name = self.entry_name.get()
        phone = self.entry_phone.get()
        email = self.entry_email.get()
        address = self.entry_address.get()

        if name and phone:
            self.manager.add_contact(name, phone, email, address)
            self.clear_entries()
            self.refresh_list()
            messagebox.showinfo("Success", "Contact added!")
        else:
            messagebox.showwarning("Warning", "Name and Phone are required.")

    def delete_contact(self):
        try:
            index = self.contact_listbox.curselection()[0]
            self.manager.delete_contact(index)
            self.refresh_list()
            self.clear_entries()
        except IndexError:
            messagebox.showwarning("Warning", "Select a contact to delete.")

    def update_contact(self):
        try:
            index = self.contact_listbox.curselection()[0]
            name = self.entry_name.get()
            phone = self.entry_phone.get()
            email = self.entry_email.get()
            address = self.entry_address.get()
            
            if name and phone:
                self.manager.update_contact(index, name, phone, email, address)
                self.refresh_list()
                messagebox.showinfo("Success", "Contact updated!")
            else:
                messagebox.showwarning("Warning", "Name and Phone cannot be empty.")
        except IndexError:
            messagebox.showwarning("Warning", "Select a contact to update.")

    def on_select(self, event):
        try:
            index = self.contact_listbox.curselection()[0]
            contact = self.manager.get_contacts()[index]
            
            self.clear_entries()
            self.entry_name.insert(0, contact['name'])
            self.entry_phone.insert(0, contact['phone'])
            self.entry_email.insert(0, contact['email'])
            self.entry_address.insert(0, contact['address'])
        except IndexError:
            pass

def run_gui():
    root = tk.Tk()
    app = ContactApp(root)
    root.mainloop()
