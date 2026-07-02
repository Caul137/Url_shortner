import psycopg2 
from psycopg2.extras import RealDictCursor
import secrets
import string

def get_connection():
     return psycopg2.connect(
        database="shortner",
        user="admin",
        password="admin123",
        host="localhost",
        port=5432
    )
get_connection()
 

def init_db():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(""" 
    CREATE TABLE IF NOT EXISTS urls 
    (
    id VARCHAR(8) PRIMARY KEY,
    original_url TEXT NOT NULL,
    shorted_url VARCHAR(255) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP 
    );
    """)
    connection.commit()
    cursor.close()
    connection.close()
init_db()

def generate_short_code(length=8):
    alphabet = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(length))
# 62^8 = 218.340.105.584.896 - 218 trilhões de combinações possíveis

def insert_url(original_url, ):
    connection = get_connection()
    cursor = connection.cursor()

    short_code = generate_short_code()

    try:
        cursor.execute("""
            INSERT INTO urls (id,original_url, shorted_url) 
            VALUES (%s, %s, %s)
            RETURNING id;
            """, (short_code,original_url, short_code))
        short = cursor.fetchone()[0]

        connection.commit()
        return short
    
    except psycopg2.errors.UniqueViolation:
        connection.rollback()
        return insert_url(original_url)

    finally:
        cursor.close()
        connection.close()




def get_orignal_url(shorted_code):
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("""
            SELECT original_url FROM urls WHERE id = %s;
        """, (shorted_code,))

        result = cursor.fetchone()[0]

        return result if result else None
    finally:
        cursor.close()
        connection.close()

def get_all_urls():
    connection = get_connection()
    cursor = connection.cursor(cursor_factory=RealDictCursor)
    try:
        cursor.execute("""
            SELECT * FROM urls;
        """)
        urls = cursor.fetchall()
        return urls
    finally:
        cursor.close()
        connection.close()

def delete_url(shorted_code):
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("""
            DELETE FROM urls WHERE id = %s;
        """, (shorted_code,))
        connection.commit()
    finally:
        cursor.close()
        connection.close()


def get_last_created_url():
    connection = get_connection()
  
    cursor = connection.cursor(cursor_factory=RealDictCursor)

    try:

        cursor.execute("""
            SELECT id, original_url, shorted_url 
            FROM urls 
            ORDER BY created_at DESC 
            LIMIT 1;
        """)
        return cursor.fetchone() 
    finally:
        cursor.close()
        connection.close()