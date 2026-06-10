import psycopg2
#connecting to database
con = psycopg2.connect(
    host='localhost',
    database = 'libary_db',
    user = 'postgres',
    port = '5432'
)
cursor = con.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS BOOKS (
                    id serial primary key,
                    title varchar(200),
                    author varchar(100),
                    genre varchar(50),
                    year_published INT
                    )

""")
con.commit()
print("taable books create successfully")

cursor.close()
con.close()