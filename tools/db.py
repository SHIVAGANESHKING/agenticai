import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def get_personnel_by_name(name: str) -> dict:
    """
    Retrieves personnel details from the database for a given name.
    """
    try:
        conn = psycopg2.connect(os.getenv("DATABASE_URL"))
        cur = conn.cursor()
        cur.execute("SELECT name, email, position FROM personnel WHERE name ILIKE %s", (f"%{name}%",))
        person = cur.fetchone()
        cur.close()
        conn.close()
        if person:
            return {"name": person[0], "email": person[1], "position": person[2]}
        else:
            return {"error": f"No personnel found with the name '{name}'"}
    except Exception as e:
        return {"error": f"Database error: {e}"}
