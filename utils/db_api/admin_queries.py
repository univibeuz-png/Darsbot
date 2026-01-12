import sqlite3


def add_product(file_id: str, description: str, price: float):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        insert into product(file_id, description, price) values(?,?,?)
        """,
        (file_id, description, price),
    )

    conn.commit()
    conn.close()
