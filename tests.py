import pytest

from test_data import BOOKS_WITH_GENRES, BOOK_WITHOUT_GENRE, EMPTY_GENRE, FAVOURITE_BOOK, SCIFI_GENRE, DETECTIVE_GENRE, HORROR_GENRE


class TestBooksCollector:

    def test_add_new_book_add_two_books_books_added(self, collector):
        # добавляем две книги
        collector.add_new_book('Властелин колец')
        collector.add_new_book('Цветы для Элджернона')

        # проверяем, что добавилось именно две
        assert len(collector.get_books_genre()) == 2

        # проверяем, что обе книги присутствуют в books_genre
        assert 'Властелин колец' in collector.get_books_genre()
        assert 'Цветы для Элджернона' in collector.get_books_genre()

    @pytest.mark.parametrize('book_name', ['', 'A' * 41])
    def test_add_new_book_empty_or_too_long_name_book_not_added(self, collector, book_name):
        # добавляем книгу с пустым или слишком длинным названием
        collector.add_new_book(book_name)

        # проверяем, что книга не была добавлена
        assert book_name not in collector.get_books_genre()

    def test_set_book_genre_existent_genre_genre_set(self, collector):
        # добавляем книгу
        collector.add_new_book('Звездные войны')

        # устанавливаем жанр
        collector.set_book_genre('Звездные войны', 'Фантастика')

        # проверяем, что жанр установлен правильно
        assert collector.get_book_genre('Звездные войны') == 'Фантастика'

    def test_set_book_genre_nonexistent_genre_genre_not_set(self, collector):
        # добавляем книгу
        collector.add_new_book('Звездные войны')

        # пытаемся установить жанр, которого нет в списке жанров
        collector.set_book_genre('Звездные войны', 'Несуществующий жанр')

        # проверяем, что жанр не был установлен
        assert collector.get_book_genre('Звездные войны') == ''

    def test_get_book_genre_existing_book_with_genre_genre_returned(self, books_with_all_genres_collector):
        # проверяем, что метод возвращает правильный жанр
        book = list(BOOKS_WITH_GENRES.keys())[0]
        expected_genre = BOOKS_WITH_GENRES[book]
        assert books_with_all_genres_collector.get_book_genre(book) == expected_genre

    def test_get_book_genre_existing_book_without_genre_empty_genre_returned(self, book_without_genre):
        # проверяем, что метод возвращает пустую строку для книги без жанра
        assert book_without_genre.get_book_genre(BOOK_WITHOUT_GENRE) == EMPTY_GENRE

    @pytest.mark.parametrize('genre,expected_books', [
        (SCIFI_GENRE, list(dict(filter(lambda item: item[1] == SCIFI_GENRE, BOOKS_WITH_GENRES.items())).keys())),
        (DETECTIVE_GENRE, list(dict(filter(lambda item: item[1] == DETECTIVE_GENRE, BOOKS_WITH_GENRES.items())).keys())),
        (HORROR_GENRE, list(dict(filter(lambda item: item[1] == HORROR_GENRE, BOOKS_WITH_GENRES.items())).keys()))
    ])
    def test_get_books_with_specific_genre_books_with_specified_genre_returned(self, books_with_all_genres_collector, genre, expected_books):
        # проверяем, что метод возвращает правильные книги для заданного жанра
        assert books_with_all_genres_collector.get_books_with_specific_genre(genre) == expected_books

    def test_get_books_genre_all_books_with_genre_returned(self, books_with_all_genres_collector):
        # проверяем, что метод возвращает все книги с их жанрами
        assert books_with_all_genres_collector.get_books_genre() == BOOKS_WITH_GENRES

    def test_get_books_for_children_children_book_book_returned(self, collector):
        # добавляем книгу с подходящим детям жанром
        collector.add_new_book('Звездные войны')
        collector.set_book_genre('Звездные войны', 'Фантастика')

        # проверяем, что метод возвращает книгу для детей
        assert collector.get_books_for_children() == ['Звездные войны']

    @pytest.mark.parametrize('book_name,genre', [('Сияние', 'Ужасы'), ('Шерлок Холмс', 'Детективы')])
    def test_get_books_for_children_nonchildren_book_no_books_returned(self, collector, book_name, genre):
        # добавляем книгу с жанром, который не подходит детям
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)

        # проверяем, что метод не возвращает книгу с неподходящим жанром
        assert collector.get_books_for_children() == []

    def test_get_list_of_favorites_books_favorites_returned(self, collector_with_favorite_book):
        # проверяем, что метод возвращает список избранных книг
        assert collector_with_favorite_book.get_list_of_favorites_books() == [FAVOURITE_BOOK]

    def test_add_book_in_favorites_book_added(self, books_with_all_genres_collector):
        # добавляем книгу в избранное
        books_with_all_genres_collector.add_book_in_favorites('Шерлок Холмс')

        # проверяем, что книга добавлена в избранное
        assert books_with_all_genres_collector.get_list_of_favorites_books() == ['Шерлок Холмс']

    def test_delete_book_from_favorites_book_deleted(self, books_with_all_genres_collector):
        # добавляем книгу и добавляем её в избранное
        books_with_all_genres_collector.add_book_in_favorites('Шерлок Холмс')

        # удаляем книгу из избранного
        books_with_all_genres_collector.delete_book_from_favorites('Шерлок Холмс')

        # проверяем, что книга удалена из избранного
        assert books_with_all_genres_collector.get_list_of_favorites_books() == []
