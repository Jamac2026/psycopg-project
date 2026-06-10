# psycopg-project

A Python project that connects to a PostgreSQL database using psycopg2.

## Features
- Create a books table
- Insert one or many books
- Fetch one or all books

## Setup
1. Install dependencies:
   pip install psycopg2

2. Create the database in PostgreSQL:
   CREATE DATABASE libary_db;

3. Run create_table.py to set up the table:
   python create_table.py

## Files
- `db.py` - database connection helper
- `create_table.py` - creates the books table
- `insert_one.py` - inserts a single book
- `insert_many.py` - inserts multiple books
- `fetch_one.py` - fetches a book by id
- `fetch_all.py` - fetches all books