# Product Requirements Document (PRD)

**Project Title:** Python Custom Synthetic Data Gen (Synthetic QA Dataset Generator)
**Category:** Python & Go - Advanced AI & Custom Engines
**Target Audience:** Machine Learning Engineers.

## 1. Executive Summary & Objective
Evaluating RAG systems requires gold-standard QA datasets. This project creates a custom Python pipeline that generates synthetic Question-Answer pairs from text chunks. It uses a mocked LLM API to simulate how a large language model would read a text chunk and generate relevant questions and answers, exporting them as a structured JSON dataset.

## 2. Core Features & Capabilities
- **Chunk Processing:** Iterates over a list of text chunks.
- **Mock LLM Integration:** Simulates calling an LLM to generate Q&A pairs (in a real scenario, this connects to OpenAI or local LLM).
- **JSON Export:** Saves the generated dataset in a standard JSON format suitable for RAG evaluation.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `json`, `random`

### 3.1 Required Directory Structure
```text
Synthetic_QA_Dataset_Generator/
├── Synthetic_QA_Dataset_Generator_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── qa_generator.py
└── tests/
    └── test_qa_generator.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Python Data Science Tooling.
- **Commit Strategy:** 
  - `init custom synthetic QA dataset generator`
  - `implement mock LLM logic for question generation`
  - `add JSON export and unit tests`

## 5. Security & Edge Cases
- **Token Limits:** Simulates truncation to avoid overly large outputs.
- **Invalid Data:** Gracefully handles empty chunks.
