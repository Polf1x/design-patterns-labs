class Handler:
    def __init__(s, nxt=None): s.next = nxt
    def handle(s, name, mb): return s.next.handle(name, mb) if s.next else "Принято"
class FormatCheck(Handler):
    def handle(s, name, mb):
        return super().handle(name, mb) if name.endswith((".jpg", ".png")) else "Неверный формат"
class SizeCheck(Handler):
    def handle(s, name, mb):
        return super().handle(name, mb) if mb <= 10 else "Слишком большой файл"
chain = FormatCheck(SizeCheck())
for n, m in [("a.jpg", 2), ("b.txt", 1), ("c.png", 20)]: print(n, chain.handle(n, m))
