import sqlite3


def test_critical_incidents():

    connection = sqlite3.connect("boms.db")

    cursor = connection.cursor()

    result = cursor.execute("""
    SELECT COUNT(*)
    FROM Incidents
    WHERE Priority = 'Critical'
    """)

    total = result.fetchone()[0]

    connection.close()

    assert total >= 1
