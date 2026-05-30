import sqlite3


def test_inventory_count():

    connection = sqlite3.connect("boms.db")

    cursor = connection.cursor()

    result = cursor.execute("""
    SELECT COUNT(*)
    FROM Inventory
    """)

    total = result.fetchone()[0]

    connection.close()

    assert total == 19
