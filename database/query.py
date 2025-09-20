from .connect import get_connection

def is_register(chat_id):
    with get_connection() as db:
        with db.cursor() as dbc:
            try:
                dbc.execute("select * from users where chat_id = %s",(chat_id,))
                return dbc.fetchone()
            except Exception as e:
                print("HATOLIK", e)
                return None

def get_users():
    db = get_connection()
    dbc = db.cursor()
    dbc.execute("SELECT * FROM users")
    rows = dbc.fetchall()
    dbc.close()
    db.close()
    return rows


def save_users(fullname, phone, chat_id, long, lat, username=None):
    with get_connection() as db:
        with db.cursor() as dbc:
            try:
                dbc.execute("""
                    INSERT INTO users (fullname, phone, chat_id, long, lat, username) values (%s, %s, %s, %s, %s, %s)
                """, (fullname, phone, chat_id, long, lat, username))
                db.commit()
                return "Success"
            except Exception as e:
                print("HATOLIK", e)
                return None


def get_foods():
    try:
        with get_connection() as db:
            with db.cursor() as dbc:
                dbc.execute("SELECT * FROM food")
                foods = dbc.fetchall()
                return foods
    except Exception as e:
        print("HATOLIK get_foods:", e)
        return []

def get_food(id):
    try:
        with get_connection() as db:
            with db.cursor() as dbc:
                dbc.execute("SELECT * FROM food WHERE id = %s", (id,))
                food = dbc.fetchone()
                return food
    except Exception as e:
        print("HATOLIK get_food:", e)
        return None