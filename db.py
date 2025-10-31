import sqlite3, json

class DB:
    def __init__(self, path='music.db'):
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self._init()

    def _init(self):
        c = self.conn.cursor()
        c.execute('CREATE TABLE IF NOT EXISTS queue (id INTEGER PRIMARY KEY, title TEXT, file_path TEXT, duration INTEGER)')
        self.conn.commit()

    def add_song(self, title, path, duration):
        c = self.conn.cursor()
        c.execute('INSERT INTO queue (title, file_path, duration) VALUES (?,?,?)', (title, path, duration))
        self.conn.commit()

    def get_queue(self):
        c = self.conn.cursor()
        c.execute('SELECT title FROM queue ORDER BY id')
        return [r[0] for r in c.fetchall()]

    def pop_next(self):
        c = self.conn.cursor()
        c.execute('SELECT id, title, file_path FROM queue ORDER BY id LIMIT 1')
        row = c.fetchone()
        if not row: return None
        c.execute('DELETE FROM queue WHERE id=?', (row[0],))
        self.conn.commit()
        return {'title': row[1], 'file_path': row[2]}
