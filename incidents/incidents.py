import sqlite3


def view_incidents():

    connection = sqlite3.connect("boms.db")

    cursor = connection.cursor()

    results = cursor.execute("""
    SELECT *
    FROM Incidents
    """)

    print("\nINCIDENTS\n")

    for row in results:
        print(row)

    connection.close()