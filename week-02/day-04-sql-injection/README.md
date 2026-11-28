# Day 4 — SQL Injection

## Learning objectives

- Explain how unsafe query construction can mix data with SQL syntax.
- Compare string concatenation with parameterized queries.
- Describe likely impact and the limits of a syntax-error observation.
- Apply layered database-input and error-handling defenses.

## Core concepts

SQL injection occurs when untrusted input is incorporated into SQL in a way that changes the query's intended structure. It can expose or alter data and, depending on database permissions and application behavior, cause more serious impact. A malformed input causing a syntax error is evidence of an error condition; by itself, it does not prove that injection succeeded.

With **parameterized queries**, SQL structure and values are sent separately. The database treats bound values as data rather than executable SQL syntax. Input validation is still useful for business rules, but validation alone is not a substitute for parameterization.

## Tools and environment

- **Reported environment:** Kali Linux in VirtualBox.
- **Reported tools:** Python and SQLite.
- **Reported work:** Created a SQLite database and `students` table with sample records; built a vulnerable concatenated query and a secure parameterized version.
- The database file, exact schema, sample records, source code, and malformed test input were not supplied. The code below is a minimal instructional example, not a copy of the lab implementation.

## Practical exercises performed

The learner reported creating the local database/table and comparing a vulnerable Python SQL query using string concatenation with a secure parameterized query. Malformed input produced SQL syntax errors in the exercise. No exact input, output, or database contents are reproduced or inferred.

## Commands and code examples

This local-only Python example uses a temporary in-memory SQLite database and fictional records. It illustrates the unsafe pattern and the safer parameter binding; it does not include an exploit payload.

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute(
    "CREATE TABLE students (student_id INTEGER PRIMARY KEY, name TEXT)"
)
connection.executemany(
    "INSERT INTO students (name) VALUES (?)",
    [("Example Student A",), ("Example Student B",)],
)

name = "Example Student A"

# Vulnerable pattern: input is incorporated into SQL syntax.
unsafe_sql = (
    "SELECT student_id, name FROM students WHERE name = '" + name + "'"
)

# Safe pattern: SQL structure and input value are passed separately.
safe_rows = connection.execute(
    "SELECT student_id, name FROM students WHERE name = ?",
    (name,),
).fetchall()
```

Do not pass untrusted input into `unsafe_sql`; it is shown only to identify the vulnerable construction. The question-mark placeholder is SQLite's parameter style. Other database drivers may use different placeholder syntax.

| Command | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `python3 --version` | Displays the selected Python interpreter version. | Confirming the runtime before a local exercise. | A version string if Python 3 is installed. |
| `sqlite3 :memory:` | Opens a temporary in-memory SQLite session when the CLI is installed. | Exploring SQL without creating a persistent database file. | An interactive SQL prompt; exit with `.quit`. |

The commands are examples and were not reported as the exact commands used. Python's built-in `sqlite3` module can be used even if the `sqlite3` shell program is not installed.

## Expected observations

A malformed string-concatenated query may fail with a database syntax error; the exact error depends on input and SQLite version. A parameterized query should treat the bound value as a value and return matching rows, if any. This expected behavior is conceptual; no exact output is claimed.

## Security implications

Unsafe construction can let input affect query logic. Verbose database errors may disclose implementation details. Excessive database permissions can increase the impact of a flaw. Parameterization prevents the common data-as-code issue for values, but SQL identifiers or sort directions generally cannot be safely bound as ordinary values and require fixed allowlists.

## Defensive recommendations

- Use parameterized queries for all untrusted values.
- Use allowlists for dynamic identifiers such as column or table names.
- Give database accounts only the permissions required by the application.
- Return generic errors to clients while logging appropriate diagnostic details securely.
- Keep dependencies and database engines maintained; test authorization and data-access logic separately.

## What I learned

The reported comparison demonstrated why SQL string concatenation is unsafe and how parameterized queries separate SQL structure from user data. The exercise also surfaced syntax errors from malformed input.

## Limitations and lessons learned

No exact schema, source file, test input, error text, or query output was supplied. A local SQLite demonstration does not assess other database drivers, application routes, authorization, or deployment configuration.

## Suggested future exercises

Add a small local unit test that checks benign input and an input containing SQL punctuation against the parameterized implementation. Assert that the query returns only the intended data, without printing or publishing sensitive records.
