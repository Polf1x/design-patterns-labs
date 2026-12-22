from abc import ABC, abstractmethod
class ByName:
    def sort(s, p): return sorted(p)
class BySize:
    def sort(s, p): return sorted(p, key=lambda x: x[1])
class Exporter(ABC):
    @abstractmethod
    def header(s): ...
    @abstractmethod
    def row(s, n, m): ...
    def __init__(s, strategy): s.strategy = strategy
    def export(s, p): return s.header() + "".join(s.row(*x) for x in s.strategy.sort(p))
class CsvExporter(Exporter):
    def header(s): return "name,mb\n"
    def row(s, n, m): return f"{n},{m}\n"
class TextExporter(Exporter):
    def header(s): return "Фотографии:\n"
    def row(s, n, m): return f"- {n}: {m} МБ\n"
data = [("море", 5), ("лес", 2)]
print(CsvExporter(ByName()).export(data)); print(TextExporter(BySize()).export(data))
