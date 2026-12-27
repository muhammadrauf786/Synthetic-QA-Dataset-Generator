# Synthetic QA Dataset Generator: Mock QA Pairs from Text Chunks in Python

A small Python pipeline skeleton that turns a list of document text chunks into question, answer, and context records and exports them as JSON, showing the shape of a synthetic QA dataset for RAG evaluation. Generation is mocked: four fixed question templates chosen at random and a canned answer, with no LLM call.

Full write-up: https://muhammadrauf.com/synthetic-qa-dataset-generator-python/

## Features

- Chunk processing: takes a list of strings, skips empty and whitespace-only chunks
- Mock generation: one of four generic question templates per chunk via random.choice
- Canned answer: first 30 characters of the chunk plus a fixed phrase, context preserved in full
- JSON export: indented UTF-8 file with ensure_ascii disabled, so non-English text stays readable
- Zero runtime dependencies: json, random, and typing from the standard library

## Installation

```bash
git clone https://github.com/muhammadrauf786/Synthetic-QA-Dataset-Generator.git
cd Synthetic-QA-Dataset-Generator
python src/qa_generator.py
```

Requires Python 3.9 or newer per the PRD. requirements.txt pins pytest 8.0.0 for tests only. There is no package metadata, so import from the repository root as src.qa_generator.

## Usage

```python
from src.qa_generator import QAGenerator

chunks = [
    "Quantum computing relies on qubits which can exist in multiple states simultaneously.",
    "The Python programming language is known for its readability and vast ecosystem.",
    ""  # skipped
]

generator = QAGenerator()
dataset = generator.generate_dataset(chunks)
generator.export_to_json(dataset, "qa_dataset.json")
```

Each record has question, answer, and context keys. The demo in src/qa_generator.py prints the same structure for two sample chunks.

## Testing

```bash
python -m unittest discover -s tests -v
```

Verified on 2026-12-27: two tests pass and one errors. test_empty_chunks passes None into generate_dataset, which calls .strip() on every item and raises AttributeError before its assertion runs. The empty and whitespace skipping itself works when tested directly.

## Limitations

- No LLM: questions are four fixed templates that ignore chunk content, and answers are canned, so output is not grounded gold-standard evaluation data
- No seed parameter: question assignment uses global random, so runs differ unless the caller seeds random first
- Crashes with AttributeError on None and non-string chunks
- Answer truncation appends an ellipsis unconditionally, even for two-character chunks
- No document loading or chunking, no deduplication, no question-type control, no multi-hop or unanswerable questions, no quality filtering
- Schema is only question, answer, context: no id, source, chunk index, model, or prompt version metadata
- Export overwrites silently, does not create parent folders, and writes a JSON array only, no JSONL

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). The None guard in generate_dataset, with the existing test made to pass, is a clean first contribution.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related RAG and AI automation work: https://muhammadrauf.com/ai-solutions/
