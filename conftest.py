import pytest
from main import BooksCollector
from test_data import BOOKS_WITH_GENRES, BOOK_WITHOUT_GENRE, EMPTY_GENRE, FAVOURITE_BOOK


@pytest.fixture
def collector():
    return BooksCollector()

@pytest.fixture
def book_without_genre(collector):
    collector.books_genre[BOOK_WITHOUT_GENRE] = EMPTY_GENRE
    return collector

@pytest.fixture
def books_with_all_genres_collector(collector):
    collector.books_genre.update(BOOKS_WITH_GENRES)
    return collector

@pytest.fixture
def collector_with_favorite_book(books_with_all_genres_collector):
    books_with_all_genres_collector.favorites.append(FAVOURITE_BOOK)
    return books_with_all_genres_collector
