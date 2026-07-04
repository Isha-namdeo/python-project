inventory={}
# store product and quantity
while True:
    print("1.add product")
    print("2.view inventory")
    print("3.update quantity")
    print("4.exit")

    choice=input("enter choices").strip()

    if choice =="1":
        item=input("enter product:").strip()
        qty=int(input("enter quantity:"))
        inventory[item]= qty
        print("product added")

    elif choice=="2":
        if not inventory:
            print("inventory is empty")
        else:
            print("inventory list")
            for item,qty in inventory.items():
             print(item, qty)

    elif choice == "3":
        item=input("enter a product").strip()
        if item in inventory:
            add_qty=int(input("add quantity"))
            inventory[item]+=add_qty
            print("add quantity")
        else:
            print("not found")

    elif choice == "4":
        break

    else:
        print("Invalid choices" )