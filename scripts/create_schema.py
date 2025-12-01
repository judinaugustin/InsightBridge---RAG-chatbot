# scripts/create_schema.py
from database.maria import get_connection

def main():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            # Equipment Table
            cur.execute("""
            CREATE TABLE IF NOT EXISTS equipment (
                id INT AUTO_INCREMENT PRIMARY KEY,
                serial_no VARCHAR(64) UNIQUE,
                name VARCHAR(128),
                model VARCHAR(64),
                location VARCHAR(128)
            )""")
            
            # Documents Table (for Vector Sync)
            cur.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INT AUTO_INCREMENT PRIMARY KEY,
                content TEXT NOT NULL,
                title VARCHAR(255) NOT NULL
            )""")

            # Sensor Logs
            cur.execute("""
            CREATE TABLE IF NOT EXISTS sensor_logs (
                id INT AUTO_INCREMENT PRIMARY KEY,
                equipment_id INT,
                timestamp DATETIME,
                sensor_type VARCHAR(64),
                value DOUBLE,
                FOREIGN KEY (equipment_id) REFERENCES equipment(id)
            )""")
            
            # Maintenance Records
            cur.execute("""
            CREATE TABLE IF NOT EXISTS maintenance_records (
                id INT AUTO_INCREMENT PRIMARY KEY,
                equipment_id INT,
                date DATE,
                issue_found TEXT,
                resolution TEXT,
                UNIQUE KEY equip_date (equipment_id, date)
            )""")
            
        conn.commit()
        print("Schema successfully created (Equipment, Documents, Sensor Logs, Maintenance).")
    finally:
        conn.close()

if __name__ == "__main__":
    main()