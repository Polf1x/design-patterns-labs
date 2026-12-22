class Draft:
    name = "черновик"
    def next(s, photo): photo.set_state(Published())
class Published:
    name = "опубликовано"
    def next(s, photo): photo.set_state(Archived())
class Archived:
    name = "в архиве"
    def next(s, photo): print("Дальше состояний нет")
class Logger:
    def update(s, photo): print(photo.title, "->", photo.state.name)
class Photo:
    def __init__(s, title): s.title, s.state, s.observers = title, Draft(), []
    def set_state(s, st):
        s.state = st
        for o in s.observers: o.update(s)
    def next(s): s.state.next(s)
p = Photo("море"); p.observers.append(Logger())
for _ in range(3): p.next()
