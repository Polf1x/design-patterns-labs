from queue import Queue
from threading import Thread
class Producer:
    def __init__(s, q): s.q = q
    def run(s, names):
        for n in names: s.q.put(n)
        s.q.put(None)
class Consumer:
    def __init__(s, q): s.q = q
    def run(s):
        while (n := s.q.get()) is not None: print("Создана миниатюра:", n)
q = Queue(maxsize=2)
t = Thread(target=Consumer(q).run); t.start()
Producer(q).run(["a.jpg", "b.jpg", "c.jpg"]); t.join()
