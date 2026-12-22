import sqlite3
class Photo:
    def __init__(s, title, id=None): s.title, s.id = title, id
class PhotoRepository:
    def __init__(s, path=":memory:"):
        s.db = sqlite3.connect(path)
        s.db.execute("create table if not exists photos(id integer primary key, title text)")
    def add(s, p):
        p.id = s.db.execute("insert into photos(title) values(?)", (p.title,)).lastrowid; s.db.commit()
    def all(s): return [Photo(t, i) for i, t in s.db.execute("select id, title from photos")]
    def remove(s, id): s.db.execute("delete from photos where id=?", (id,)); s.db.commit()
r = PhotoRepository(); r.add(Photo("море")); r.add(Photo("лес")); r.remove(1)
for p in r.all(): print(p.id, p.title)
