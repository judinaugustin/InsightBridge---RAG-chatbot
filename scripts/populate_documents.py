# scripts/populate_documents.py
from database.maria import run_sql

def seed_documents():
    # Using INSERT IGNORE or checking duplicates is better, but simple insert for now
    sql = """
    INSERT INTO documents (content, title) VALUES
    ('Standard Operating Procedure for E-Box Transformer maintenance. Steps: 1. Isolate power source. 2. Open main compartment. 3. Inspect oil levels. 4. Tighten loose bolts.', 'E-Box SOP'),
    ('Troubleshooting inverter overheating: Common causes include blocked cooling fans, high ambient temperature (>45C), or failing thermal paste. Recommended monitoring: Check hourly.', 'Inverter Overheating Guide'),
    ('Plant A Safety Guidelines: All personnel must wear PPE (Helmet, Vest). Emergency contacts: Plant Manager (555-0199). In case of fire, proceed to Assembly Point B.', 'Plant A Safety')
    """
    run_sql(sql)
    print("Documents table populated.")

if __name__ == "__main__":
    seed_documents()