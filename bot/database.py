import sqlite3


DB = "database.db"


def connect():
    return sqlite3.connect(DB)


def init_db():

    db = connect()
    cur = db.cursor()


    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY,
        balance INTEGER DEFAULT 0,
        wallet TEXT DEFAULT '',
        wallet_type TEXT DEFAULT '',
        admin INTEGER DEFAULT 0
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS withdrawals(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        amount INTEGER,
        status TEXT DEFAULT 'pending'
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS news(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        text TEXT
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS bots(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        text TEXT
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS top(
        id INTEGER PRIMARY KEY,
        text TEXT
    )
    """)


    db.commit()
    db.close()



# -------- USERS --------

def add_user(user_id):

    db = connect()
    cur = db.cursor()

    cur.execute(
        "INSERT OR IGNORE INTO users(id) VALUES(?)",
        (user_id,)
    )

    db.commit()
    db.close()



def get_user(user_id):

    db = connect()
    cur = db.cursor()

    cur.execute(
        "SELECT * FROM users WHERE id=?",
        (user_id,)
    )

    user = cur.fetchone()

    db.close()

    return user



def make_admin(user_id):

    db = connect()
    cur = db.cursor()

    cur.execute(
        "UPDATE users SET admin=1 WHERE id=?",
        (user_id,)
    )

    db.commit()
    db.close()



def add_balance(user_id, amount):

    db = connect()
    cur = db.cursor()

    cur.execute(
        "UPDATE users SET balance=balance+? WHERE id=?",
        (amount,user_id)
    )

    db.commit()
    db.close()



# -------- WALLET --------

def set_wallet(user_id, wallet_type, wallet):

    db = connect()
    cur = db.cursor()

    cur.execute(
        """
        UPDATE users
        SET wallet=?, wallet_type=?
        WHERE id=?
        """,
        (wallet,wallet_type,user_id)
    )

    db.commit()
    db.close()



# -------- WITHDRAW --------

def create_withdraw(user_id, amount):

    db = connect()
    cur = db.cursor()

    cur.execute(
        """
        INSERT INTO withdrawals(user_id,amount)
        VALUES(?,?)
        """,
        (user_id,amount)
    )

    db.commit()
    db.close()



def get_withdrawals():

    db = connect()
    cur = db.cursor()

    cur.execute(
        "SELECT * FROM withdrawals"
    )

    data = cur.fetchall()

    db.close()

    return data



def update_withdraw(withdraw_id,status):

    db = connect()
    cur = db.cursor()

    cur.execute(
        """
        UPDATE withdrawals
        SET status=?
        WHERE id=?
        """,
        (status,withdraw_id)
    )

    db.commit()
    db.close()



# -------- NEWS --------

def add_news(text):

    db = connect()
    cur = db.cursor()

    cur.execute(
        "INSERT INTO news(text) VALUES(?)",
        (text,)
    )

    db.commit()
    db.close()



def get_news():

    db = connect()
    cur = db.cursor()

    cur.execute(
        "SELECT text FROM news ORDER BY id DESC"
    )

    data = cur.fetchall()

    db.close()

    return [x[0] for x in data]



# -------- BOTS --------

def add_bot(text):

    db = connect()
    cur = db.cursor()

    cur.execute(
        "INSERT INTO bots(text) VALUES(?)",
        (text,)
    )

    db.commit()
    db.close()



def get_bots():

    db = connect()
    cur = db.cursor()

    cur.execute(
        "SELECT text FROM bots ORDER BY id DESC"
    )

    data = cur.fetchall()

    db.close()

    return [x[0] for x in data]



# -------- TOP --------

def set_top(text):

    db = connect()
    cur = db.cursor()

    cur.execute("DELETE FROM top")

    cur.execute(
        "INSERT INTO top(id,text) VALUES(1,?)",
        (text,)
    )

    db.commit()
    db.close()



def get_top():

    db = connect()
    cur = db.cursor()

    cur.execute(
        "SELECT text FROM top WHERE id=1"
    )

    data = cur.fetchone()

    db.close()

    if data:
        return data[0]

    return "Топ пока пуст"
