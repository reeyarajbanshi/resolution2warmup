import argparse
import sys
import os
import json

CONTACT_FILE = "contacts.json"

def load_contacts():
    if not os.path.exists(CONTACT_FILE):
        return []
    with open (CONTACT_FILE, "r") as file:
        return json.load(file)

def save_contact(contacts):
    with open(CONTACT_FILE, "w") as file:
        json.dump(contacts, file, indent=2)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("contact", type=str, nargs="*", help="Contact name and email to add")
    parser.add_argument("-l", "--list", help="List all contacts", action="store_true")
    parser.add_argument("-d", "--delete", type=int, help="Delete contact by id")
    args = parser.parse_args()

    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit(1)

    if args.list:
        contacts = load_contacts()
        for contact in contacts:
            print(f"{contact["id"]}: {contact["contact"]}")
        sys.exit(0)
    elif args.delete:
        contacts = load_contacts()
        new_contacts = []
        for contact in contacts:
            if contact["id"] != args.delete:
                new_contacts.append(contact)
        contacts = new_contacts
        save_contact(new_contacts)
        print(f"Contact with id of {args.delete} deleted")
    elif args.contact:
        contacts = load_contacts()
        if len(contacts) == 0:
            new_id = 1
        else:
            new_id = contacts[-1]["id"] + 1
        contacts.append({"id": new_id, "contact": args.contact})
        save_contact(contacts)
        print(f"Contact {args.contact} saved with ID of {new_id}")


if __name__ == "__main__":
    main()