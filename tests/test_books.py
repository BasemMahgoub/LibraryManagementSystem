
import pytest
import books as book_module


@pytest.fixture(autouse=True)
def reset_books():
    book_module.books.clear()
    book_module.next_book_id = 1


# Normal Tests

def test_add_book():
    result = book_module.add_book("Python", "Ahmed", 5)

    assert result is True
    assert len(book_module.books) == 1


def test_get_all_books():
    book_module.add_book("Python", "Ahmed", 5)

    result = book_module.get_all_books()

    assert len(result) == 1
    assert result[0]["title"] == "Python"


def test_search_book():
    book_module.add_book("Python Basics", "Ahmed", 3)

    result = book_module.search_book("python")

    assert len(result) == 1


# Edge Case Tests

def test_add_book_with_empty_title():
    result = book_module.add_book("", "Ahmed", 5)

    assert result is False


def test_add_book_with_zero_copies():
    result = book_module.add_book("Python", "Ahmed", 0)

    assert result is False


def test_search_non_existing_book():
    result = book_module.search_book("Java")

    assert result == []


# Exception Tests

def test_add_book_with_string_copies():
    result = book_module.add_book("Python", "Ahmed", "five")

    assert result is False

#pull request test
def test_count_available_books():
    book_module.add_book("Python", "Ahmed", 3)
    book_module.add_book("Java", "Mohamed", 2)

    result = book_module.count_available_books()

    assert result == 2