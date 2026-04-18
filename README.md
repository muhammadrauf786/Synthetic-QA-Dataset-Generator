# Custom Synthetic QA Dataset Generator

![License](https://img.shields.io/badge/license-MIT-blue.svg)

This repository implements a **Synthetic QA Dataset Generator** in Python. When evaluating a Retrieval-Augmented Generation (RAG) system, it is vital to have gold-standard question-answer pairs tied to document chunks. This project builds a pipeline to process text chunks and simulates an LLM generating those Q&A pairs for evaluation frameworks.

> **White-Hat Educational Disclaimer:** This tool is for educational purposes regarding synthetic data generation and complies fully with GitHub's Terms of Service.

## Features
- **Chunk Processing:** Consumes strings representing document chunks.
- **Mock LLM Generation:** Randomly assigns plausible analytical questions to the context, creating synthetic "answers".
- **JSON Exporter:** Outputs an easily readable JSON dataset ready for fine-tuning or evaluation ingestion.

## Setup
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the script to see synthetic Q&A generation:
```bash
python src/qa_generator.py
```

Run tests:
```bash
pytest tests/
```

## License
MIT License. See the `LICENSE` file for details.
