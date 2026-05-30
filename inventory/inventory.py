import sqlite3


def view_inventory():

    connection = sqlite3.connect("boms.db")

    cursor = connection.cursor()

    results = cursor.execute("""
    SELECT *
    FROM Inventory
    """)

    print("\nINVENTORY\n")

    for row in results:
        print(row)

    connection.close()
