# Written Reflection

## Assumptions (Question, Assumption, Risk)

**Question:** What does Maya consider low stock?
**Assumption:** Five or fewer copies counts as low stock, including zero.
**Risk:** Books sell at different rates, so one threshold may warn too early or too late. I would confirm the threshold with Maya.

**Question:** Should capitalization or surrounding spaces create separate books?
**Assumption:** Titles are matched without capitalization differences or surrounding spaces. The first accepted title is preserved for display.
**Risk:** Different editions with the same title would be combined. I would ask whether Maya needs edition-level tracking.

**Question:** What happens when a removal exceeds available stock?
**Assumption:** Reject the entire removal and leave the quantity unchanged.
**Risk:** The transaction might represent a real sale with an incorrect quantity. Maya would need to review and correct the reported line.

## The 3+ edge cases you found and handled

The run read 430 lines, processed 410, and skipped 20. Each skipped line printed its number and a specific reason.

1. **Nonnumeric quantity — line 177**
   `ADD,Little Women,five,Classic`
   The quantity cannot be converted to an integer. The program catches ValueError and skips the line.

2. **Unknown command — line 309**
   `ADDD,War and Peace,5,Classic`
   The program rejects the unsupported command instead of guessing what it means.

3. **Extra fields — line 359**
   `ADD,The Picture of Dorian Gray,7,Gothic,extra,fields`
   ADD requires four fields. The program rejects the line rather than ignoring extra values.

4. **Unknown book — line 202**
   `REMOVE,Nonexistent Item Nobody Ever Added,3`
   The program checks that the book exists before attempting a removal.

5. **Insufficient stock — line 254**
   `REMOVE,Alice's Adventures in Wonderland,9999`
   Only 16 copies were available. The removal method rejects the transaction before subtracting anything.

6. **Empty title — line 387**
   `SEARCH,`
   The program rejects the search because a title is required.

The program also intentionally normalizes lowercase commands and trims surrounding spaces. This allows lowercase add and prevents extra spaces around a title from creating another book.

## Function scope

Temporary variables stay local to their functions. For example, fields belongs to validate_line, while processed and skipped belong to process_transactions. Other functions cannot directly access those local names.

The inventory dictionary is passed into functions that need it. Those functions can still modify a shared Book object through its methods. Local scope does not prevent changes to shared objects.

## Search complexity: linear scan vs. dict lookup

My find_item function uses a dictionary with normalized titles as keys. Dictionary lookup takes O(1) average-case time with respect to the number of stored titles. A linear scan takes O(n).

With 25 titles, a missing linear search could check all 25 books. With 10,000 titles, it could check all 10,000. The dictionary generally avoids scanning the entire collection, although its worst-case lookup is O(n).

Normalizing the search text takes time proportional to the title's length. The dictionary uses O(n) storage, and printing or exporting all books takes O(n) time.

## AI-assisted edge-case discovery

I would ask AI to suggest additional invalid transactions and explain the expected result for each one.

One example prompt would be: "Suggest invalid ADD, REMOVE, and SEARCH transactions for my bookstore tracker. Explain how to verify that rejected transactions leave inventory unchanged."

I would check the suggestions with a separate small input list. For example, I would create a book with three copies, attempt to remove four, and confirm that three copies remain. These are proposed additional checks, not tests I have already run.

## One real AI prompt, checked

**Exact prompt:**

"Explain why my bookstore tracker uses a dictionary instead of a list to find books. Keep it simple and give one example using 25 books versus 10,000 books."

**Technique:** I asked a focused question, provided the project context, and specified a simple explanation with a concrete comparison.

**Exact response excerpt:**

"The title is a **key** connected to its `Book` object."

**How I checked it:** The implementation stores each Book object under a normalized title key. The find_item function retrieves it with:

    return items.get(name.strip().casefold())

The terminal output showed successful searches for books such as Dracula and Middlemarch. This supports that retrieval works for the supplied batch. The run did not benchmark lookup speed, so its output alone does not prove O(1) average-case complexity.

**AI use:** This exchange helped explain the search approach. Earlier AI assistance also helped draft the implementation; I ran it against the supplied transaction file and reviewed the results.