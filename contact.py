contacts = []
while True:
    print("\n--Contact List--")
    print("1. Add to Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Remove Contact")
    print("5. Quit")

    choice = input("Choose a option:")
    if choice == "1":
        name = input("Enter name:")
        number = input("Enter number:")
        contacts.append({'name': name, 'number': number})
        print(f'{name} has been added to Contacts')

    if choice == "2":
        if len(contacts) == 0:
            print("Your contact is empty")
        else:
            for index, contacts in enumerate(contacts, start=1):
                print(f'{index}. {contacts['name']} - {contacts['number']}')
    if choice == "3":
        search = input("Enter name:")
        found = False
        for contact in contacts:
            if contact['name'].lower() == search.lower():
                print(f'{contact['name']} - {contact['number']}')
                found = True
        if not found:
            print("contact not found")
    if choice == "4":
        contact_del = input("Contact to delete:")
        found = False
        for key in contacts:
            if key['name'].lower() == contact_del.lower():
                contacts.remove(key)
                print(f'{contact_del} has been removed')
                found = True
        if not found:
            print("contact doesn't exist")
    if choice == "5":
        print("Goodbye")
        break
