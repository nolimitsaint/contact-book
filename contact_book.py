"""
Contact Book: a small CLI program for storing and managing contacts.

Contacts are stored in a JSON file (contacts.json) in the current directory.
Each contact has: name, phone, email.

NOTE: This is a working v1. It does not yet validate user input or handle
file/I-O errors gracefully. That is the intended follow-up task.
"""

import json
import os
import re

DATA_FILE = "contacts.json"

_PHONE_RE = re.compile(r"^[\d\s\-()]+$")


def _validate_name(name):
    if not name or not name.strip():
        raise ValueError("Name cannot be empty.")


def _validate_phone(phone):
    if not phone or not _PHONE_RE.match(phone) or not any(c.isdigit() for c in phone):
        raise ValueError(
            "Phone number must contain only digits, spaces, dashes, and "
            "parentheses, and at least one digit."
        )


def _validate_email(email):
    if "@" not in email or "." not in email.split("@", 1)[1]:
        raise ValueError('Email must contain an "@" and a "." after it.')


def load_contacts():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(
                f"Corrupted contacts file: {DATA_FILE} contains invalid JSON ({e})"
            ) from e


def save_contacts(contacts):
    with open(DATA_FILE, "w") as f:
        json.dump(contacts, f, indent=2)


def add_contact(contacts, name, phone, email):
    _validate_name(name)
    _validate_phone(phone)
    _validate_email(email)
    contact = {"name": name, "phone": phone, "email": email}
    contacts.append(contact)
    save_contacts(contacts)
    return contact


def remove_contact(contacts, name):
    for i, c in enumerate(contacts):
        if c["name"].lower() == name.lower():
            removed = contacts.pop(i)
            save_contacts(contacts)
            return removed
    return None


def search_contact(contacts, name):
    results = []
    for c in contacts:
        if name.lower() in c["name"].lower():
            results.append(c)
    return results


def update_contact(contacts, name, phone=None, email=None):
    for c in contacts:
        if c["name"].lower() == name.lower():
            if phone is not None:
                _validate_phone(phone)
            if email is not None:
                _validate_email(email)
            if phone is not None:
                c["phone"] = phone
            if email is not None:
                c["email"] = email
            save_contacts(contacts)
            return c
    return None


def list_contacts(contacts):
    return sorted(contacts, key=lambda c: c["name"].lower())


def print_contact(c):
    print(f"{c['name']} | {c['phone']} | {c['email']}")


def print_menu():
    print("\n--- Contact Book ---")
    print("1. Add contact")
    print("2. Remove contact")
    print("3. Search contact")
    print("4. Update contact")
    print("5. List all contacts")
    print("6. Quit")


def main():
    try:
        contacts = load_contacts()
    except ValueError as e:
        print(f"Error: {e}")
        contacts = []

    while True:
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email: ")
            try:
                add_contact(contacts, name, phone, email)
                print(f"Added {name}.")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "2":
            name = input("Name to remove: ")
            removed = remove_contact(contacts, name)
            if removed:
                print(f"Removed {removed['name']}.")
            else:
                print("Contact not found.")

        elif choice == "3":
            name = input("Search for: ")
            results = search_contact(contacts, name)
            if results:
                for c in results:
                    print_contact(c)
            else:
                print("No matches found.")

        elif choice == "4":
            name = input("Name to update: ")
            phone = input("New phone (blank to keep current): ")
            email = input("New email (blank to keep current): ")
            try:
                updated = update_contact(
                    contacts,
                    name,
                    phone=phone if phone else None,
                    email=email if email else None,
                )
                if updated:
                    print(f"Updated {updated['name']}.")
                else:
                    print("Contact not found.")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "5":
            for c in list_contacts(contacts):
                print_contact(c)

        elif choice == "6":
            print("Goodbye.")
            break

        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    main()
