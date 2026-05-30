
import sqlite3

# open connection
connection = sqlite3.connect("boms.db")

# create cursor
cursor = connection.cursor()

# Create stations table
cursor.execute("""
create table if not exists Stations (
               StationID integer primary key autoincrement,
               StationName text not null
               )
""")
# Initial stations
stations = [
    ("Breakfast Station",),
    ("Bakery Station",),
    ("Beverage Station",)
]
# Insert stations only if they do not exist
for station in stations:
    cursor.execute(
        """
        SELECT StationName
        FROM Stations
        WHERE StationName = ?
        """,
        station
    )
    existing_station = cursor.fetchone()
    if existing_station is None:
        cursor.execute(
            """
            INSERT INTO Stations (StationName)
            VALUES (?)
            """,
            station
        )
# Create inventory tabble
cursor.execute("""
CREATE TABLE IF NOT EXISTS Inventory (
    ProductID INTEGER PRIMARY KEY AUTOINCREMENT,
    ProductName TEXT NOT NULL,
    Quantity REAL NOT NULL,
    Unit TEXT NOT NULL,
    MinimumStock REAL NOT NULL,
    StationID INTEGER NOT NULL,
    FOREIGN KEY (StationID)
        REFERENCES Stations (StationID)
)
""")
# initial inventory products
products = [
    # Breakfast Station (StationID = 1)

    ("Sunny-side Eggs", 50, "pcs", 10, 1),
    ("Bacon", 20, "kg", 5, 1),
    ("Smoked Salmon", 15, "kg", 5, 1),
    ("Avocado", 30, "pcs", 10, 1),
    ("Omelettes", 40, "pcs", 10, 1),
    ("Salad", 20, "bowls", 5, 1),
    ("Smoked Butter", 15, "kg", 3, 1),
    ("Bread", 50, "slices", 10, 1),
    ("French Toast", 25, "pcs", 5, 1),
    ("Steak", 10, "kg", 2, 1),

    # Bakery Station (StationID = 2)

    ("Croissants", 40, "pcs", 10, 2),
    ("Brownie", 20, "pcs", 5, 2),
    ("Carrot Cake", 10, "pcs", 3, 2),

    # Beverage Station (StationID = 3)

    ("Coffee Beans", 10, "kg", 2, 3),
    ("Milk", 25, "liters", 5, 3),
    ("Tea", 50, "bags", 10, 3),
    ("Orange Juice", 20, "liters", 5, 3),
    ("Hot Chocolate", 15, "liters", 3, 3),
    ("Water", 100, "liters", 20, 3)
]
# insert products only of they do not exist
for product in products:
    cursor.execute("""
        SELECT ProductName
        FROM Inventory
        WHERE ProductName = ?
        """,
                   (product[0],)
                   )
    existing_product = cursor.fetchone()
    if existing_product is None:
        cursor.execute(
            """
        INSERT INTO Inventory
        (
            ProductName,
            Quantity,
            Unit,
            MinimumStock,
            StationID
        )
        VALUES (?, ?, ?, ?, ?)
        """,
            product
        )
#Create Incidents tabble
cursor.execute("""
CREATE TABLE IF NOT EXISTS Incidents(
    IncidentID INTEGER PRIMARY KEY AUTOINCREMENT,
    Title TEXT NOT NULL,
    Description TEXT NOT NULL,
    Priority TEXT NOT NULL,
    Status TEXT NOT NULL,
    StationID INTEGER NOT NULL,
    FOREIGN KEY (StationID)
        REFERENCES Stations (StationID)
               )
""")
#initial incidents
incidents = [
 # Beverage Station (StationID = 3)
    (
        "Coffee Machine Failure",
        "Machine stopped working during breakfast service",
        "Critical",
        "Open",
        3
    ),
# Breakfast Station (StationID = 1)
    (
        "Burned French Toast",
        "French toast overcooked during preparation",
        "Medium",
        "Open",
        1
    ),
 # Bakery Station (StationID = 2)
    (
        "Croissants Out of Stock",
        "No croissants available for guests",
        "High",
        "Open",
        2
    )
]
# insert incidents only of they do not exist
for incident in incidents:
    cursor.execute("""
        SELECT Title
        FROM Incidents
        WHERE Title = ?
        """,
                   (incident[0],)
                   )
    existing_incident = cursor.fetchone()
    if existing_incident is None:
        cursor.execute(
            """
        INSERT INTO Incidents
        (
        Title ,
        Description ,
        Priority ,
        Status,
        StationID
        )
        VALUES (?, ?, ?, ?, ?)
        """,
            incident
        )
           
# Save changes
connection.commit()

print("Database setup completed successfully")

# Close connection
connection.close()
