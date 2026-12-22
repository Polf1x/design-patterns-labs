"""Фабричный метод и Прототип в менеджере фотографий."""
import copy
from abc import ABC, abstractmethod


class Photo:
    def __init__(self, name, kind, tags=None):
        self.name, self.kind, self.tags = name, kind, tags or []

    def clone(self):
        """Прототип: независимая копия объекта."""
        return copy.deepcopy(self)

    def __str__(self):
        return f"{self.name} ({self.kind}), теги: {', '.join(self.tags) or 'нет'}"


class Importer(ABC):
    @abstractmethod
    def create_photo(self, name) -> Photo:
        """Фабричный метод."""

    def import_photo(self, name, library):
        photo = self.create_photo(name)
        library.append(photo)
        return photo


class JpegImporter(Importer):
    def create_photo(self, name):
        return Photo(name + ".jpg", "JPEG")


class RawImporter(Importer):
    def create_photo(self, name):
        return Photo(name + ".raw", "RAW", ["требует обработки"])


if __name__ == "__main__":
    library = []
    original = JpegImporter().import_photo("море", library)
    RawImporter().import_photo("горы", library)
    duplicate = original.clone()
    duplicate.name = "море_копия.jpg"
    duplicate.tags.append("копия")
    library.append(duplicate)
    print(*library, sep="\n")
