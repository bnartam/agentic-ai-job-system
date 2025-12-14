import psycopg2
from app.config import DATABASE_URL

conn = psycopg2.connect(DATABASE_URL)

def save_job(title, company, status):
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO jobs(title, company, status) VALUES (%s,%s,%s)",
        (title, company, status)
    )
    conn.commit()
    cur.close()
