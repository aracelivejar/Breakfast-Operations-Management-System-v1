import sqlite3


def test_inventory_exists():

    connection = sqlite3.connect("boms.db")

    cursor = connection.cursor()

    results = cursor.execute("""
    SELECT *
    FROM Inventory
    """)

    total = results.fetchone()[0]

    connection.close()

    assert total > 0
