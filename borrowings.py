
from books import books
from members import members

borrowings = []
next_borrowing_id = 1


def borrow_book(member_id, book_id):
    global next_borrowing_id

    member = next(
        (m for m in members if m["id"] == member_id),
        None
    )

    book = next(
        (b for b in books if b["id"] == book_id),
        None
    )

    if member is None or book is None:
        return False

    if book["available_copies"] <= 0:
        return False

    borrowing = {
        "id": next_borrowing_id,
        "member_id": member_id,
        "book_id": book_id,
        "status": "borrowed"
    }

    borrowings.append(borrowing)
    book["available_copies"] -= 1
    next_borrowing_id += 1

    return True


def return_book(borrowing_id):
    borrowing = next(
        (
            b for b in borrowings
            if b["id"] == borrowing_id
            and b["status"] == "borrowed"
        ),
        None
    )

    if borrowing is None:
        return False

    book = next(
        (b for b in books if b["id"] == borrowing["book_id"]),
        None
    )

    if book is None:
        return False

    book["available_copies"] += 1
    borrowing["status"] = "returned"

    return True


def get_active_borrowings():
    return [
        b for b in borrowings
        if b["status"] == "borrowed"
    ]


def get_borrowing_history(member_id):
    return [
        b for b in borrowings
        if b["member_id"] == member_id
    ]
