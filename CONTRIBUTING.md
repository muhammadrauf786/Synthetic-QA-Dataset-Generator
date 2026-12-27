# Contributing

Thanks for your interest in Synthetic QA Dataset Generator.

## Setup

- Python 3.9 or newer
- Clone the repo and run `python src/qa_generator.py`
- Run tests with `python -m unittest discover -s tests -v`

## Process

- Open an issue first for schema changes, generation behaviour, or export format changes.
- Every behaviour change needs tests, including empty, whitespace, None, and non-string chunks, duplicate chunks, and Unicode export.
- Keep the mock honest: never present template output as grounded or gold-standard data in code, docs, or examples.
- Standard library only unless a dependency is clearly justified. A real LLM integration should be optional and key-free in tests.
- One focused change per pull request, with test output in the description.
