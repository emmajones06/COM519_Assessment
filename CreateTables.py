def CreateTables():
        sqlQuery = """
        CREATE TABLE IF NOT EXISTS Category (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        description TEXT
        );
        
            
        CREATE TABLE IF NOT EXISTS Item (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        description TEXT,
        categoryID INTEGER NOT NULL,
        price REAL NOT NULL,
        stock INTEGER NOT NULL,
        FOREIGN KEY (categoryID) REFERENCES Category(id) ON DELETE SET NULL
        );
        
        CREATE TABLE IF NOT EXISTS Employee (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
        );
        
        CREATE TABLE IF NOT EXISTS Customer (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        phoneNo TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        );
        
        CREATE TABLE IF NOT EXISTS Basket (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customerID INTEGER UNIQUE NOT NULL,
        status TEXT DEFAULT 'active',
        FOREIGN KEY (customerID) REFERENCES Customer(id) ON DELETE CASCADE
        );
        
        CREATE TABLE IF NOT EXISTS BasketItem (
        basketID INTEGER,
        itemID INTEGER,
        quantity INTEGER NOT NULL,
        PRIMARY KEY (BasketID, ItemID),
        FOREIGN KEY (BasketID) REFERENCES Basket(id) ON DELETE CASCADE,
        FOREIGN KEY (ItemID) REFERENCES Item(id) ON DELETE CASCADE
        );
        
        CREATE TABLE IF NOT EXISTS "Order" (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    CustomerID INTEGER,
    status TEXT DEFAULT 'pending',
    DateCreated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    DateClosed TIMESTAMP,
    FOREIGN KEY (CustomerID) REFERENCES Customer(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS OrderItem (
    OrderID INTEGER,
    ItemID INTEGER,
    quantity INTEGER NOT NULL,
    PRIMARY KEY (OrderID, ItemID),
    FOREIGN KEY (OrderID) REFERENCES "Order"(id) ON DELETE CASCADE,
    FOREIGN KEY (ItemID) REFERENCES Item(id) ON DELETE CASCADE
);






    """