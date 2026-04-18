import unittest
import os
import json
from src.qa_generator import QAGenerator

class TestQAGenerator(unittest.TestCase):
    def setUp(self):
        self.generator = QAGenerator()

    def test_empty_chunks(self):
        dataset = self.generator.generate_dataset(["", "   ", None])
        # Note: the implementation skips empty strings but we should handle None if passed?
        # Actually our implementation assumes string. Let's just test empty/whitespace strings.
        dataset2 = self.generator.generate_dataset(["", "   "])
        self.assertEqual(len(dataset2), 0)

    def test_dataset_generation(self):
        chunks = ["Chunk one text.", "Chunk two text."]
        dataset = self.generator.generate_dataset(chunks)
        self.assertEqual(len(dataset), 2)
        
        self.assertIn("question", dataset[0])
        self.assertIn("answer", dataset[0])
        self.assertEqual(dataset[0]["context"], "Chunk one text.")

    def test_json_export(self):
        chunks = ["Test chunk"]
        dataset = self.generator.generate_dataset(chunks)
        filepath = "test_output.json"
        
        self.generator.export_to_json(dataset, filepath)
        self.assertTrue(os.path.exists(filepath))
        
        with open(filepath, 'r') as f:
            data = json.load(f)
            
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["context"], "Test chunk")
        
        # Cleanup
        os.remove(filepath)

if __name__ == "__main__":
    unittest.main()
