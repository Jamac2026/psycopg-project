import psycopg2

def get_connection():
    con = psycopg2.connect(
        host='localhost',
        database='libary_db',
        user='postgres',
        port='5432'
    )
    return con