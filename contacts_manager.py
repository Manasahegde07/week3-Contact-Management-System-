# Contact Management System
# Week 3 Project – Functions & Dictionaries

import json
import os

DATA_FILE = "contacts_data.json"

# ------------------ File Operations ------------------

def load_contacts():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return {}

def save_contacts(contacts):
    with open(DATA_FILE, "w") as file:
        json.dump(contacts, file, indent=4)

# ------------------ Validation ------------------

def validate_phone(phone):
    phone = phone.strip()
    return phone.isdigit() and len(phone) == 10

# ------------------ CRUD Functions ------------------

def add_contact(contacts):
    print("\n--- Add New Contact ---")
    name = input("Enter name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    if name in contacts:
        print("Contact already exists.")
        return

    phone = input("Enter phone number (10 digits): ").strip()
    if not validate_phone(phone):
        print("Invalid phone number.")
        return

    email = input("Enter email (optional): ").strip()
    group = input("Enter group (Friends/Family/Work): ").strip() or "Other"

    contacts[name] = {
        "phone": phone,
        "email": email,
        "group": group
    }

    save_contacts(contacts)
    print("✅ Contact added successfully!")

def search_contact(contacts):
    term = input("Enter name to search: ").lower()
    found = False

    for name, info in contacts.items():
        if term in name.lower():
            print(f"\nName : {name}")
            print(f"Phone: {info['phone']}")
            print(f"Email: {info['email']}")
            print(f"Group: {info['group']}")
            found = True

    if not found:
        print("No contact found.")

def update_contact(contacts):
    name = input("Enter contact name to update: ").strip()

    if name not in contacts:
        print("Contact not found.")
        return

    phone = input("Enter new phone number: ").strip()
    if validate_phone(phone):
        contacts[name]["phone"] = phone

    email = input("Enter new email: ").strip()
    if email:
        contacts[name]["email"] = email

    save_contacts(contacts)
    print("✅ Contact updated successfully!")

def delete_contact(contacts):
    name = input("Enter contact name to delete: ").strip()

    if name in contacts:
        confirm = input("Are you sure? (y/n): ").lower()
        if confirm == "y":
            del contacts[name]
            save_contacts(contacts)
            print("✅ Contact deleted.")
    else:
        print("Contact not found.")

def display_all(contacts):
    if not contacts:
        print("No contacts available.")
        return

    print("\n--- All Contacts ---")
    for name, info in contacts.items():
        print("----------------------------")
        print(f"Name : {name}")
        print(f"Phone: {info['phone']}")
        print(f"Email: {info['email']}")
        print(f"Group: {info['group']}")

# ------------------ Menu ------------------

def main_menu():
    contacts = load_contacts()

    while True:
        print("""
==============================
 CONTACT MANAGEMENT SYSTEM
==============================
1. Add Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. View All Contacts
6. Exit
==============================
""")

        choice = input("Enter choice (1-6): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            update_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            display_all(contacts)
        elif choice == "6":
            print("Thank you for using Contact Manager!")
            break
        else:
            print("Invalid choice.")

# ------------------ Run Program ------------------

main_menu()
