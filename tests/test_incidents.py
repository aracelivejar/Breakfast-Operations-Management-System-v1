import sqlite3


def test_incidents_exist():

    connection = sqlite3.connect("boms.db")

    cursor = connection.cursor()

    results = cursor.execute("""
    SELECT COUNT(*)
    FROM Incidents
    """)

    total = results.fetchone()[0]

    connection.close()

    assert total > 0
