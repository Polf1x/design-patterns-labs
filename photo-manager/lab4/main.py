from abc import ABC, abstractmethod
class Item(ABC):
    @abstractmethod
    def size(self): ...
class Photo(Item):
    def __init__(s, mb): s.mb = mb
    def size(s): return s.mb
class Album(Item):
    def __init__(s): s.items = []
    def add(s, i): s.items.append(i); return s
    def size(s): return sum(i.size() for i in s.items)
class Compressed(Item):
    def __init__(s, item): s.item = item
    def size(s): return s.item.size() / 2
a = Album().add(Photo(4)).add(Album().add(Compressed(Photo(6))))
print("Размер альбома, МБ:", a.size())
