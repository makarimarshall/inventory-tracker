"""Track bookstore stock from a batch of ADD, REMOVE, and SEARCH lines.

Run from the project's top folder:
    python3 analysis/inventory.py
"""

import json


class Book:
    """Store a book's title, copy count, and shelving genre."""

    def __init__(self, title, quantity, genre):
        """Create a book with its title, quantity, and genre."""
        self.title = title
        self.quantity = quantity
        self.genre = genre

    def is_low_stock(self):
        """Return whether five or fewer copies remain."""
        return self.quantity <= 5

    def add_copies(self, quantity):
        """Add a positive integer quantity to this book's stock."""
        if quantity <= 0:
            raise ValueError("quantity must be greater than zero")
        self.quantity += quantity

    def remove_copies(self, quantity):
        """Remove copies, rejecting invalid amounts before changing stock."""
        if quantity <= 0:
            raise ValueError("quantity must be greater than zero")
        if quantity > self.quantity:
            raise ValueError(
                f"cannot remove {quantity}; only {self.quantity} available"
            )
        self.quantity -= quantity


def read_batch_file(filepath):
    """Read a file and return its lines unchanged for later validation."""
    with open(filepath, "r", encoding="utf-8") as batch_file:
        return batch_file.readlines()


def validate_line(line):
    """Return parsed transaction fields, or raise ValueError with a reason."""
    if not line.strip():
        raise ValueError("blank line")

    fields = [field.strip() for field in line.strip().split(",")]
    command = fields[0].upper()

    expected_fields = {"ADD": 4, "REMOVE": 3, "SEARCH": 2}

    if command not in expected_fields:
        raise ValueError(f"unknown command: {fields[0]!r}")

    if len(fields) != expected_fields[command]:
        raise ValueError(
            f"{command} needs {expected_fields[command]} fields; "
            f"received {len(fields)}"
        )

    title = fields[1]
    if not title:
        raise ValueError("book title is empty")

    if command == "SEARCH":
        return command, title, None, None

    try:
        quantity = int(fields[2])
    except ValueError:
        raise ValueError(
            f"quantity must be an integer; received {fields[2]!r}"
        ) from None

    if quantity <= 0:
        raise ValueError("quantity must be greater than zero")

    genre = fields[3] if command == "ADD" else None

    if command == "ADD" and not genre:
        raise ValueError("genre is empty")

    return command, title, quantity, genre


def find_item(items, name):
    """Find a book by its trimmed, case-insensitive title, or return None."""
    return items.get(name.strip().casefold())


def process_transactions(lines):
    """Apply valid lines and return books indexed by normalized title."""
    items = {}
    processed = 0
    skipped = 0

    for line_number, line in enumerate(lines, start=1):
        try:
            command, title, quantity, genre = validate_line(line)
            book = find_item(items, title)

            if command == "ADD":
                if book is None:
                    key = title.casefold()
                    items[key] = Book(title, quantity, genre)
                else:
                    if book.genre.casefold() != genre.casefold():
                        raise ValueError(
                            f"genre conflicts with existing genre "
                            f"{book.genre!r}"
                        )
                    book.add_copies(quantity)

            elif command == "REMOVE":
                if book is None:
                    raise ValueError(
                        f"cannot remove unknown book: {title!r}"
                    )
                book.remove_copies(quantity)

            elif command == "SEARCH":
                if book is None:
                    print(f"SEARCH: {title} | not found")
                else:
                    print(
                        f"SEARCH: {book.title} | "
                        f"{book.quantity} copies | {book.genre}"
                    )

            processed += 1

        except ValueError as error:
            skipped += 1
            print(f"SKIP line {line_number}: {error}")

    print("\nTRANSACTION TOTALS")
    print(f"Lines read: {len(lines)}")
    print(f"Processed: {processed}")
    print(f"Skipped: {skipped}")

    return items


def export_to_json(items, filepath="inventory.json"):
    """Write book records to a JSON list and return the exported count."""
    records = []

    for book in items.values():
        records.append(
            {
                "title": book.title,
                "quantity": book.quantity,
                "genre": book.genre,
                "low_stock": book.is_low_stock(),
            }
        )

    with open(filepath, "w", encoding="utf-8") as output_file:
        json.dump(records, output_file, indent=2, ensure_ascii=False)

    return len(records)


def print_summary(items):
    """Print every book, total copies, and a separate low-stock list."""
    print("\nBOOKSTORE INVENTORY")

    total_copies = 0
    for book in items.values():
        print(
            f"{book.title} | {book.quantity} copies | {book.genre}"
        )
        total_copies += book.quantity

    print(f"\nTitles tracked: {len(items)}")
    print(f"Total copies: {total_copies}")

    print("\nLOW STOCK: FIVE OR FEWER COPIES")
    low_stock_count = 0

    for book in items.values():
        if book.is_low_stock():
            print(f"{book.title} | {book.quantity} copies")
            low_stock_count += 1

    if low_stock_count == 0:
        print("No books are currently low on stock.")


if __name__ == "__main__":
    lines = read_batch_file("data/bookstore_transactions.txt")
    items = process_transactions(lines)
    print_summary(items)
    exported_count = export_to_json(items)
    print(f"\nExported {exported_count} books to inventory.json")