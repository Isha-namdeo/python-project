contacts={}
# add contact
def add_contacts():
    name= input("enter a name")
    phone=input("enter a phone number")

    contacts[name]=phone
    print("contact added succesfully")


# view contact 
def view_contacts():
    if not contacts:
        print("contact not found")
        return
    
    print("contact list")
    for name, phone in contacts.items():
        print(f"{name}:{phone}")
    print()

def search_contacts():
    name=input("enter a name to search")
    if name in contacts:
        print(f"{name}'s number is{contacts[name]}")

    else:
        print("contact not found")

def update_contacts():
    name=input("enter a name to update")

    if name in contacts:
     new_phone=["enter a new phone number"]
     contacts[name] = new_phone

     print("contact updated succesfully")

    else:
        print("contact not found")


def delete_contacts():
    name=input("enter a name to delete")

    if name in contacts:
        del contacts[name]
        print("contact deleted succesfully")

    else:
        print("contact not found")

while True:
    print("....contact book list.....")
    print("1.add contact")
    print("2.view contact")
    print("3.search contact")
    print("4.update contact")
    print("5 delete contact")
    print("6 exit")

    choice=input("enter your choice").strip()

    if choice == "1":
        add_contacts()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contacts()
    elif choice == "4":
        update_contacts()
    elif choice == "5":
        delete_contacts()
    elif choice == "6":
        print("exit from contact list")
        break
    else:
        print("invalid choices")