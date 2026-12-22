class EventStore:
    def __init__(s): s.events = []
    def append(s, kind, name): s.events.append((kind, name))
class Library:
    def __init__(s, store): s.store = store
    def add(s, n): s.store.append("added", n)
    def delete(s, n): s.store.append("deleted", n)
    def photos(s):
        result = []
        for kind, n in s.store.events:
            if kind == "added": result.append(n)
            elif n in result: result.remove(n)
        return result
lib = Library(EventStore()); lib.add("море"); lib.add("лес"); lib.delete("море")
print("Журнал:", lib.store.events); print("Состояние:", lib.photos())
