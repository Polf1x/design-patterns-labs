"""Адаптер и Мост в менеджере фотографий."""
from abc import ABC, abstractmethod


class OldCamera:
    """Сторонний класс с неподходящим интерфейсом."""
    def read_card(self):
        return "IMG_001;Море|IMG_002;Горы"


class PhotoSource(ABC):
    @abstractmethod
    def get_photos(self) -> list: ...


class CameraAdapter(PhotoSource):
    """Адаптер: приводит OldCamera к интерфейсу PhotoSource."""
    def __init__(self, camera):
        self.camera = camera

    def get_photos(self):
        return [tuple(item.split(";")) for item in self.camera.read_card().split("|")]


class Renderer(ABC):
    """Мост: сторона реализации (способ вывода)."""
    @abstractmethod
    def render(self, rows) -> str: ...


class TextRenderer(Renderer):
    def render(self, rows):
        return "\n".join(f"{file}: {title}" for file, title in rows)


class HtmlRenderer(Renderer):
    def render(self, rows):
        items = "".join(f"<li>{title} ({file})</li>" for file, title in rows)
        return f"<ul>{items}</ul>"


class Album:
    """Мост: сторона абстракции (что показываем)."""
    def __init__(self, source, renderer):
        self.source, self.renderer = source, renderer

    def rows(self):
        return self.source.get_photos()

    def show(self):
        return self.renderer.render(self.rows())


class SortedAlbum(Album):
    def rows(self):
        return sorted(super().rows(), key=lambda row: row[1])


if __name__ == "__main__":
    source = CameraAdapter(OldCamera())
    print(Album(source, TextRenderer()).show())
    print(SortedAlbum(source, HtmlRenderer()).show())
