import sqlite3

def get_channels_from_database():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT channel_id FROM channels')
    channels = cursor.fetchall()
    conn.close()
    return [channel[0] for channel in channels]

def delete_channel_from_database(channel_id: int) -> bool:
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM channels WHERE channel_id = ?', (channel_id,))
    changes = cursor.rowcount
    conn.commit()
    conn.close()
    return changes > 0  

def add_channel_to_database(channel_id: int) -> bool:
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS channels (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                channel_id BIGINT UNIQUE NOT NULL
            )
        ''')

        cursor.execute('INSERT INTO channels (channel_id) VALUES (?)', (channel_id,))
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False
