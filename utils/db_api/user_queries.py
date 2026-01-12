import sqlite3

def add_user(fullname, username, phone_number, user_id, lang = 'uz'):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        insert or ignore into users(fullname, username_tg, phone_number, user_id,language) values(?,?,?,?,?)
    
    """,(fullname,username,phone_number,user_id,lang))

    conn.commit()
    conn.close()

def check_user_indatabase(user_id):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        select * from users where user_id=?
    """,(user_id,))

    result = cursor.fetchone()
    conn.close()
    if result == ():
        return False
    else:
        return True
    