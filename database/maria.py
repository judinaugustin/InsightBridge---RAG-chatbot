# database/maria.py
import os
import pymysql
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        user=os.getenv("DB_USER", "ragguy"),
        password=os.getenv("DB_PASS", "strongpassword"),
        database=os.getenv("DB_NAME", "energy_ai"),
        cursorclass=pymysql.cursors.DictCursor
    )

def get_schema_string():
    """
    Fetches the CREATE TABLE statements to help the LLM understand the DB structure.
    """
    conn = get_connection()
    schema_str = []
    try:
        with conn.cursor() as cur:
            cur.execute("SHOW TABLES")
            tables = [list(row.values())[0] for row in cur.fetchall()]
            
            for table in tables:
                cur.execute(f"SHOW CREATE TABLE {table}")
                res = cur.fetchone()
                if res and 'Create Table' in res:
                    schema_str.append(res['Create Table'])
    except Exception as e:
        print(f"[Schema Error] Could not fetch schema: {e}")
        return ""
    finally:
        conn.close()
    return "\n\n".join(schema_str)

def run_sql(query, params=None):
    """
    Executes a query. Returns (columns, rows) for SELECT, or ([], []) for others.
    """
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(query, params or ())
            
            # If it's a SELECT statement (has description)
            if cur.description:
                rows = cur.fetchall()
                cols = [d[0] for d in cur.description]
                return cols, rows
            
            # For INSERT/UPDATE/DELETE
            conn.commit()
            return [], []
    except Exception as e:
        print(f"[DB Error] SQL Failed: {query}\nError: {e}")
        return [], []
    finally:
        conn.close()