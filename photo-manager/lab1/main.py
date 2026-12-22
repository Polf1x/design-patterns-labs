"""Менеджер фотографий. Паттерны: Одиночка (Singleton) и Строитель (Builder)."""
import json
from dataclasses import dataclass, asdict, field
from pathlib import Path

DATA_FILE = Path(__file__).with_name("photos.json")


@dataclass
class Photo:
    title: str
    path: str
    date: str = ""
    album: str = "Без альбома"
    tags: list = field(default_factory=list)
    rating: int = 0

    def __str__(self):
        tags = ", ".join(self.tags) or "нет"
        return (f"{self.title} [{self.album}] {self.date} "
                f"оценка: {self.rating}, теги: {tags}, файл: {self.path}")


class PhotoBuilder:
    """Строитель: пошагово собирает объект Photo."""

    def __init__(self, title: str, path: str):
        if not title or not path:
            raise ValueError("Название и путь обязательны")
        self._data = {"title": title, "path": path, "tags": []}

    def date(self, value: str):
        if value:
            self._data["date"] = value
        return self

    def album(self, value: str):
        if value:
            self._data["album"] = value
        return self

    def tag(self, value: str):
        value = value.strip().lower()
        if value and value not in self._data["tags"]:
            self._data["tags"].append(value)
        return self

    def rating(self, value: int):
        if not 0 <= value <= 5:
            raise ValueError("Оценка должна быть от 0 до 5")
        self._data["rating"] = value
        return self

    def build(self) -> Photo:
        return Photo(**{**self._data, "tags": list(self._data["tags"])})


class PhotoLibrary:
    """Одиночка: единственная библиотека фотографий в программе."""
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._photos = []
            cls._instance._load()
        return cls._instance

    def _load(self):
        if DATA_FILE.exists():
            data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            self._photos = [Photo(**item) for item in data]

    def _save(self):
        data = [asdict(p) for p in self._photos]
        DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2),
                             encoding="utf-8")

    def add(self, photo: Photo):
        self._photos.append(photo)
        self._save()

    def remove(self, index: int):
        if not 0 <= index < len(self._photos):
            raise ValueError("Нет фото с таким номером")
        self._photos.pop(index)
        self._save()

    def all(self):
        return list(self._photos)

    def find_by_tag(self, tag: str):
        return [p for p in self._photos if tag.strip().lower() in p.tags]


def show(photos):
    if not photos:
        print("Ничего не найдено")
    for number, photo in enumerate(photos, 1):
        print(f"{number}. {photo}")


def add_photo():
    builder = PhotoBuilder(input("Название: ").strip(), input("Путь к файлу: ").strip())
    builder.date(input("Дата: ").strip()).album(input("Альбом: ").strip())
    for tag in input("Теги через запятую: ").split(","):
        builder.tag(tag)
    builder.rating(int(input("Оценка 0-5: ") or 0))
    PhotoLibrary().add(builder.build())
    print("Фото добавлено")


def main():
    while True:
        print("\n1-Добавить 2-Показать 3-Найти по тегу 4-Удалить 0-Выход")
        choice = input("> ").strip()
        try:
            if choice == "1":
                add_photo()
            elif choice == "2":
                show(PhotoLibrary().all())
            elif choice == "3":
                show(PhotoLibrary().find_by_tag(input("Тег: ")))
            elif choice == "4":
                PhotoLibrary().remove(int(input("Номер: ")) - 1)
                print("Удалено")
            elif choice == "0":
                break
        except ValueError as error:
            print("Ошибка:", error)


if __name__ == "__main__":
    main()
