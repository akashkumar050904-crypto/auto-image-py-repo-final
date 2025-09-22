import sqlite3

def insert_caption(filename, caption):
    conn = sqlite3.connect('captions.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS captions (filename TEXT, caption TEXT)''')
    c.execute("INSERT INTO captions (filename, caption) VALUES (?, ?)", (filename, caption))
    conn.commit()
    conn.close()