# Bookstore Inventory Tracker

A Python command-line inventory tracker that helps Maya, a used-bookstore owner, track copies, find titles, and identify low stock.

## Business Scenario

Maya currently tracks inventory in a notebook. She needs reliable copy counts, quick title searches, genre information for shelving, and warnings before books run out.

## What It Does

- Reads ADD, REMOVE, and SEARCH transactions from a text file.
- Validates commands, field counts, titles, genres, and quantities.
- Rejects invalid transactions with a line number and specific reason.
- Prevents removals from making inventory negative.
- Prints the final inventory and a separate low-stock list.
- Exports book records to inventory.json.

## Findings

The supplied 430-line batch produced:

| Result | Count |
| --- | ---: |
| Processed lines | 410 |
| Skipped lines | 20 |
| Book titles tracked | 25 |
| Total copies | 1,649 |

War and Peace finished with zero copies and was the only title at or below the assumed low-stock threshold of five copies.

Skipped lines included invalid quantities, unsupported commands, incorrect field counts, empty titles, unknown books, and removals exceeding available stock.

These results describe the supplied sample batch.

## Key Decisions

Each Book object stores a title, quantity, and genre. These attributes support Maya's requests for title searches, copy counts, and shelving information.

Book methods add copies, remove copies, and check low stock. Removal checks happen before the quantity changes.

The inventory uses normalized titles as dictionary keys. Surrounding spaces and capitalization differences do not create separate entries. Different editions sharing a title are currently combined.

Dictionary lookup takes O(1) average-case time with respect to the number of titles. A linear search takes O(n). Title normalization also takes time proportional to the search text's length.

Low stock means five or fewer copies. This assumption should be confirmed with Maya.

## How to Run

Requires Python 3 and uses only the standard library.

From the repository's top folder:

```bash
python3 analysis/inventory.py
```

Input: data/bookstore_transactions.txt

Output: inventory.json, written in the current working directory.

Each run rebuilds the inventory from the transaction file; it does not load the previous JSON output.

## Reflection

- Separating file reading, validation, transaction processing, and reporting makes each function's responsibility clearer.
- Rejecting invalid transactions before changing stock protects inventory counts.
- Future improvements could include configurable stock thresholds and separate tracking for book editions.

See the [full reflection](analysis/REFLECTION.md) for assumptions, edge cases, scope, complexity, and AI verification.