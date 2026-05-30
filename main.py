from inventory.inventory import view_inventory
from incidents.incidents import view_incidents

while True:

    print("\n===== BOMS =====")
    print("1 - View Inventory")
    print("2 - View Incidents")
    print("0 - Exit")

    option = input("Select option: ")

    if option == "1":
        view_inventory()

    elif option == "2":
        view_incidents()

    elif option == "0":

        print("Goodbye")
        break
    else:
        print("Invalid option")
