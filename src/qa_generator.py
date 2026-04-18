import json
import random
from typing import List, Dict

class QAGenerator:
    def __init__(self):
        # We simulate varying questions based on keywords
        self.question_templates = [
            "What is the main topic of this text?",
            "Can you summarize the following?",
            "What key information is presented here?",
            "Explain the concept discussed in this passage."
        ]
        
    def _mock_llm_call(self, chunk: str) -> Dict[str, str]:
        """
        Simulates an LLM generating a question and answer from a chunk.
        """
        if not chunk.strip():
            return {}
            
        # Select a random question template
        # (Seeded randomly for varied mock data)
        question = random.choice(self.question_templates)
        
        # A simple simulated answer
        answer = f"Based on the text: '{chunk[:30]}...', the answer is that it discusses specific details."
        
        return {
            "question": question,
            "answer": answer,
            "context": chunk
        }

    def generate_dataset(self, chunks: List[str]) -> List[Dict[str, str]]:
        """
        Generates a dataset of QA pairs from a list of text chunks.
        """
        dataset = []
        for chunk in chunks:
            if not chunk.strip():
                continue
            qa_pair = self._mock_llm_call(chunk)
            if qa_pair:
                dataset.append(qa_pair)
        return dataset

    def export_to_json(self, dataset: List[Dict[str, str]], filepath: str):
        """
        Exports the generated dataset to a JSON file.
        """
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(dataset, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    sample_chunks = [
        "Quantum computing relies on qubits which can exist in multiple states simultaneously.",
        "The Python programming language is known for its readability and vast ecosystem.",
        "" # Should be ignored
    ]
    
    generator = QAGenerator()
    dataset = generator.generate_dataset(sample_chunks)
    
    print("Generated Synthetic Dataset:")
    print(json.dumps(dataset, indent=2))
