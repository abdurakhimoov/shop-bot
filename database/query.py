from .connect import get_connection

def is_register(chat_id):
    with get_connection() as db:
        with db.cursor() as dbc:
            query = dbc.execute("select * from users where chat_id = %s",(chat_id,))
            
            return dbc.fetchone()

def get_users():
    db = get_connection()
    dbc = db.cursor()
    dbc.execute("SELECT * FROM users")
    rows = dbc.fetchall()
    dbc.close()
    db.close()
    return rows
