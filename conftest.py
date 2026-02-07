import pytest
from main import BooksCollector

@pytest.fixture
def collector():
    return BooksCollector()

@pytest.fixture
def book_with_genre(collector):
    collector.books_genre['Звездные войны'] = 'Фантастика'
    return collector

@pytest.fixture
def book_without_genre(collector):
    collector.books_genre['Властелин колец'] = ''
    return collector

@pytest.fixture
def collector_with_favorite_book(collector):
    collector.favorites.append("Шерлок Холмс")
    return collector

@pytest.fixture
def books_with_all_genres_collector(collector):
    collector.books_genre['Звездные войны'] = 'Фантастика'
    collector.books_genre['Дюна'] = 'Фантастика'
    collector.books_genre['Шерлок Холмс'] = 'Детективы'
    collector.books_genre['Сияние'] = 'Ужасы'
    return collector
