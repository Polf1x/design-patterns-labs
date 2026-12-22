class Model:
    def __init__(s): s.photos = []
    def add(s, name): s.photos.append(name)
class View:
    def show(s, photos): print("Фото:", ", ".join(photos))
class Controller:
    def __init__(s, model, view): s.model, s.view = model, view
    def add(s, name):
        if name.strip(): s.model.add(name.strip())
        s.view.show(s.model.photos)
c = Controller(Model(), View()); c.add("море"); c.add("лес")
