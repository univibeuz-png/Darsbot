import sqlite3


def create_tables():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id integer primary key,
            fullname varchar(65) ,
            username_tg varchar(65),
            phone_number varchar(65),
            user_id integer unique,
            language varchar(2)
        )
    
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS product(
            id integer primary key autoincrement,
            file_id text not null,
            description text,
            price real not null
        )
    """)

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS channels (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            channel_id BIGINT UNIQUE NOT NULL
        )
        ''')

    conn.commit()
    conn.close()
