contacts = []
while True:
    print("--Contacts--")
    print("1. Save Contacts")
    print("2. View Contacts")
    print("3. Search Contacts")
    print("4. Delete Contacts")
    print("5. Quit")

    choice = input("Enter your Choice:")
    if choice == '1':
        name = input('Enter name:')
        number = int(input('Enter number:'))
        contacts.append({'name': name, 'number': number})
    if choice == '2':
        if len(contacts) == 0:
            print("contacts is empty")
        else:
            for index, contact in enumerate(contacts, start=1):
                print(f'{index}. {contact["name"]} - {contact["number"]}')
    if choice == "3":
        search = input("Enter name:")
        found = False
        for contact in contacts:
            if contact['name'].lower() == search.lower():
                print(f"{contact['name']}-{contact['number']}")
                found = True
        if not found:
            print("contact doesn't exist")
    if choice == "4":
        contact_del = input("Enter contact:")
        found = False
        for key in contacts:
            if key['name'].lower() == contact_del.lower():
                contacts.remove(key)
                print(f'{contact_del} has been removed')
                found = True
        if not found:
            print("contact doesn't exist")
    if choice == '5':
        print("Goodbye!")
        break
