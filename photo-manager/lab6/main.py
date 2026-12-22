class RealPhoto:
    def __init__(s, name): s.name = name; print("Загрузка с диска:", name)
    def show(s): print("Показ:", s.name)
class PhotoProxy:
    def __init__(s, name, private=False): s.name, s.private, s.real = name, private, None
    def show(s, user="гость"):
        if s.private and user != "владелец": return print("Доступ запрещён")
        s.real = s.real or RealPhoto(s.name); s.real.show()
p = PhotoProxy("семья.jpg", True)
p.show(); p.show("владелец"); p.show("владелец")
