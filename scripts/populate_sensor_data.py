# scripts/populate_sensor_data.py
import datetime
import random
from database.maria import run_sql, get_connection

def seed_equipment():
    sql = """
    INSERT IGNORE INTO equipment (serial_no, name, model, location)
    VALUES
    ('SN-EB-0001','E-Box Transformer','EB-TR-200','Plant A'),
    ('SN-EB-0002','Main Inverter','IN-500','Plant B'),
    ('SN-EB-0003','Aux Compressor','CP-01','Plant A')
    """
    run_sql(sql)
    print("Equipment seeded.")

def seed_sensor_logs(days=7, freq_per_day=6):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            # Get Equipment IDs
            cur.execute("SELECT id FROM equipment")
            eq_ids = [row['id'] for row in cur.fetchall()]
            
            base_time = datetime.datetime.now() - datetime.timedelta(days=days)
            
            print(f"Generating logs for {len(eq_ids)} devices over {days} days...")
            
            count = 0
            for d in range(days):
                for h in range(freq_per_day):
                    current_time = base_time + datetime.timedelta(days=d, hours=h*(24/freq_per_day))
                    
                    for eid in eq_ids:
                        # Simulate random voltage/temp
                        val = 220 + random.uniform(-10, 10) 
                        
                        cur.execute(
                            "INSERT INTO sensor_logs (equipment_id, timestamp, sensor_type, value) VALUES (%s, %s, %s, %s)",
                            (eid, current_time, "voltage", round(val, 2))
                        )
                        count += 1
            conn.commit()
            print(f"Inserted {count} sensor log entries.")
    finally:
        conn.close()

if __name__ == "__main__":
    seed_equipment()
    seed_sensor_logs()