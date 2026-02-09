# Sprint_4

### Описание тестов для BooksCollector

#### Добавление книг
- **test_add_new_book_add_two_books_books_added** - Проверяет что книги добавляются успешно
- **test_add_new_book_empty_or_too_long_name_book_not_added** - Проверяет, что книги с пустым или слишком длинным названием (более 40 символов) не добавляются

#### Установка жанров
- **test_set_book_genre_existent_genre_genre_set** - Проверяет установку существующего жанра для книги
- **test_set_book_genre_nonexistent_genre_genre_not_set** - Проверяет, что для книги нельзя установить несуществующий жанр

#### Получение жанров книг
- **test_get_book_genre_existing_book_with_genre_genre_returned** - Проверяет, что метод возвращает правильный жанр для книги
- **test_get_book_genre_existing_book_without_genre_empty_genre_returned** - Проверяет, что метод возвращает пустую строку для книги без жанра

#### Получение книг по жанру
- **test_get_books_with_specific_genre_books_with_specified_genre_returned** - Проверяет, что метод возвращает все книги указанного жанра

#### Получение всех книг с жанрами
- **test_get_books_genre_all_books_with_genre_returned** - Проверяет, что метод возвращает словарь всех книг с их жанрами

#### Получение книг для детей
- **test_get_books_for_children_children_book_book_returned** - Проверяет, что метод возвращает книгу, подходящую детям
- **test_get_books_for_children_nonchildren_book_no_books_returned** - Проверяет, что метод не возвращает книгу с жанром, не подходящим детям

#### Работа с избранным
- **test_get_list_of_favorites_books_favorites_returned** - Проверяет, что метод возвращает список избранных книг
- **test_add_book_in_favorites_book_added** - Проверяет добавление книги в избранное
- **test_delete_book_from_favorites_book_deleted** - Проверяет удаление книги из избранного