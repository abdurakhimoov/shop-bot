import psycopg2
from environs import Env

env = Env()
env.read_env()

def get_connection():
    db = psycopg2.connect(
        database='shop',
        user='postgres',
        password='ssdd',
        host='localhost',
        port= 5432
    )
    return db