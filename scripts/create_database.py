import sqlite3
import os

def create_database():
    """
    Creates the SQLite database and the required tables:
    plates, sales, and photos.
    """
    # Define the path for the database relative to the script's location
    db_folder = '../data'
    db_path = os.path.join(db_folder, 'plates.sqlite')

    # Create the data directory if it doesn't exist
    os.makedirs(db_folder, exist_ok=True)

    # Connect to the database (this will create the file if it doesn't exist)
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # SQL statements to create the tables
    # Using """ allows for multi-line strings
    sql_script = """
    -- The 'plates' table is the central hub for unique license plates.
    CREATE TABLE IF NOT EXISTS plates (
        plate_id INTEGER PRIMARY KEY AUTOINCREMENT,
        plate_number TEXT NOT NULL UNIQUE
    );

    -- The 'sales' table records each auction sale event.
    -- It links to a plate via a foreign key.
    CREATE TABLE sales (
        sale_id INTEGER PRIMARY KEY,
        plate_id INTEGER,
        sale_date DATE NOT NULL,
        nominal_price REAL NOT NULL,
        source_pdf_filename TEXT,
        is_split_row BOOLEAN NOT NULL DEFAULT FALSE,  -- The new field
        FOREIGN KEY(plate_id) REFERENCES plates(plate_id)
    );

    -- The 'photos' table stores links to images of plates.
    -- It also links back to a plate via a foreign key.
    CREATE TABLE IF NOT EXISTS photos (
        photo_id INTEGER PRIMARY KEY AUTOINCREMENT,
        plate_id INTEGER,
        photo_url TEXT NOT NULL,
        upload_date DATE NOT NULL,
        notes TEXT,
        FOREIGN KEY(plate_id) REFERENCES plates(plate_id)
    );
    """

    # Execute all the SQL statements at once
    cursor.executescript(sql_script)
    
    # Commit the changes and close the connection
    conn.commit()
    conn.close()

    print(f"Database created successfully at '{db_path}' with tables: plates, sales, photos.")

if __name__ == "__main__":
    create_database()