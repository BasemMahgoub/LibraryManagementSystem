
import pytest
import books
import members
import borrowings


@pytest.fixture(autouse=True)
def reset_data():
    books.books.clear()
    members.members.clear()
    borrowings.borrowings.clear()

    books.next_book_id = 1
    members.next_member_id = 1
    borrowings.next_borrowing_id = 1

    books.add_book("Python", "Ahmed", 2)
    members.register_member("Mohamed", "mohamed@gmail.com")


# Normal Tests

def test_borrow_book():
    result = borrowings.borrow_book(1, 1)

    assert result is True
    assert books.books[0]["available_copies"] == 1


def test_return_book():
    borrowings.borrow_book(1, 1)

    result = borrowings.return_book(1)

    assert result is True
    assert books.books[0]["available_copies"] == 2


def test_get_active_borrowings():
    borrowings.borrow_book(1, 1)

    result = borrowings.get_active_borrowings()

    assert len(result) == 1


# Edge Case Tests

def test_borrow_non_existing_book():
    result = borrowings.borrow_book(1, 100)

    assert result is False


def test_borrow_non_existing_member():
    result = borrowings.borrow_book(100, 1)

    assert result is False


def test_borrow_when_no_copies_available():
    books.books[0]["available_copies"] = 0

    result = borrowings.borrow_book(1, 1)

    assert result is False


# Additional Tests

def test_return_non_existing_borrowing():
    result = borrowings.return_book(100)

    assert result is False


def test_borrowing_history():
    borrowings.borrow_book(1, 1)

    result = borrowings.get_borrowing_history(1)

    assert len(result) == 1
    assert result[0]["status"] == "borrowed"


def test_cannot_return_same_book_twice():
    borrowings.borrow_book(1, 1)

    borrowings.return_book(1)

    result = borrowings.return_book(1)

    assert result is False
    assert books.books[0]["available_copies"] == 2
