class Style:
    def __init__(s, frame): s.frame = frame
class StyleFactory:
    def __init__(s): s.cache = {}
    def get(s, frame): return s.cache.setdefault(frame, Style(frame))
class Storage:
    def save(s, name): print("Сохранено:", name)
class Catalog:
    def index(s, name, style): print("В каталоге:", name, "рамка", style.frame)
class PhotoFacade:
    def __init__(s): s.styles, s.storage, s.catalog = StyleFactory(), Storage(), Catalog()
    def upload(s, name, frame):
        s.storage.save(name); s.catalog.index(name, s.styles.get(frame))
f = PhotoFacade()
for n in ["a.jpg", "b.jpg", "c.jpg"]: f.upload(n, "белая")
print("Объектов стиля:", len(f.styles.cache))
