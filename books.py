
books = []  # Main library collection and storage
next_book_id = 1


def add_book(title, author, total_copies):
    global next_book_id

    if not title or not author:
        return False

    if not isinstance(total_copies, int) or total_copies <= 0:
        return False

    book = {
        "id": next_book_id,
        "title": title,
        "author": author,
        "total_copies": total_copies,
        "available_copies": total_copies
    }

    books.append(book)
    next_book_id += 1

    return True


def get_all_books():
    return books


def search_book(title):
    results = []

    for book in books:
        if title.lower() in book["title"].lower():
            results.append(book)

    return results


def update_book(book_id, new_title, new_author, new_total_copies):
    for book in books:
        if book["id"] == book_id:

            if not new_title or not new_author:
                return False

            if not isinstance(new_total_copies, int):
                return False

            if new_total_copies < 0:
                return False

            borrowed_copies = (
                book["total_copies"] - book["available_copies"]
            )

            if new_total_copies < borrowed_copies:
                return False

            book["title"] = new_title
            book["author"] = new_author
            book["total_copies"] = new_total_copies
            book["available_copies"] = (
                new_total_copies - borrowed_copies
            )

            return True

    return False


def delete_book(book_id):
    for book in books:
        if book["id"] == book_id:

            if book["available_copies"] != book["total_copies"]:
                return False

            books.remove(book)
            return True

    return False


def get_available_copies(book_id):
    for book in books:
        if book["id"] == book_id:
            return book["available_copies"]

    return None


def get_available_books():
    available_books = []

    for book in books:
        if book["available_copies"] > 0:
            available_books.append(book)

    return available_books

def count_available_books():
    count = 0

    for book in books:
        if book["available_copies"] > 0:
            count += 1

    return count