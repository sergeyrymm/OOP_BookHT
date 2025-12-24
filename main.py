class Book:
    def __init__(self, title, author, pages=0):
        self.title = title
        self.author = author
        self._pages = pages         # «Приватный» атрибут
        self.set_pages(pages)       # Используем сеттер для валидации

    def info(self) -> str:
        return f'"{self.title}" — {self.author}, {self._pages} стр.'

    def set_pages(self, pages: int) -> None:
        if not isinstance(pages, int):
            raise TypeError("Количество страниц должно быть целым числом")
        if pages <= 0:
            raise ValueError("Количество страниц должно быть положительным")
        self._pages = pages

    def is_long(self) -> bool:
        return self._pages > 300

    def length_description(self) -> str:
        return "Длинная книга" if self.is_long() else "Короткая книга"


# Демонстрация работы
book1 = Book("Преступление и наказание", "Ф. М. Достоевский", 550)
book2 = Book("Маленький принц", "Антуан де Сент-Экзюпери", 120)

print(book1.info())
print(book1.length_description())

print(book2.info())
print(book2.length_description())

# Безопасное изменение количества страниц через сеттер
book2.set_pages(350)
print(book2.info())
print(book2.length_description())
