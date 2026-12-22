class Album:
    def __init__(s): s.photos = []
    def __iter__(s): return AlbumIterator(s.photos)
class AlbumIterator:
    def __init__(s, items): s.items, s.i = list(items), 0
    def __iter__(s): return s
    def __next__(s):
        if s.i >= len(s.items): raise StopIteration
        s.i += 1; return s.items[s.i - 1]
class AddPhoto:
    def __init__(s, album, name): s.album, s.name = album, name
    def execute(s): s.album.photos.append(s.name)
    def undo(s): s.album.photos.remove(s.name)
class History:
    def __init__(s): s.done = []
    def run(s, c): c.execute(); s.done.append(c)
    def undo(s):
        if s.done: s.done.pop().undo()
a, h = Album(), History()
h.run(AddPhoto(a, "море")); h.run(AddPhoto(a, "лес")); print(*a)
h.undo(); print(*a)
