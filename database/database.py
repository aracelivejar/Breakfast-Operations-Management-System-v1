import sqlite3

# Open a connection to the database
connection = sqlite3.connect("boms.db")

# print("Database Created successfully")

# Create a cursor
cursor = connection.cursor()

# show all stations
results = cursor.execute(
    """ select * from stations
"""
)

print("Stations found:")

station_counter = 0

for row in results:
    print(row)
    station_counter += 1


print(f"\nTotal stations: {station_counter} " )


# show inventory table
results = cursor.execute(
    """ select * from inventory
"""
)
print("\nInventory found:")

inventory_counter = 0

for row in results:
    print(row)
    inventory_counter += 1

print(f"\nTotal products: {inventory_counter} " )


#Show incident table
results = cursor.execute("""
SELECT * FROM Incidents
""")

print("\n Incidentes found: ")

incident_counter = 0

for row in results:
    print(row)
    incident_counter += 1

print(f"Total Incidentes {incident_counter}")

# Close conection
connection.close()
