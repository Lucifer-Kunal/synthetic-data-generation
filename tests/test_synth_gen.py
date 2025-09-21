import unittest
import os
import pandas as pd
from src.synth_gen import SyntheticDataGenerator

class TestSyntheticDataGenerator(unittest.TestCase):
    def setUp(self):
        self.config_path = os.path.join(os.path.dirname(__file__), '../configs/example_config.json')
        self.generator = SyntheticDataGenerator(self.config_path)

    def test_generate_data(self):
        self.generator.generate()
        output_files = os.listdir(self.generator.output_path)
        self.assertGreater(len(output_files), 0, "No output files generated.")
        
        for file in output_files:
            df = pd.read_csv(os.path.join(self.generator.output_path, file))
            self.assertGreater(len(df), 0, f"The file {file} is empty.")
            self.assertEqual(df.shape[1], len(self.generator.config['tables'][0]['fields']), 
                             f"The number of columns in {file} does not match the configuration.")

if __name__ == "__main__":
    unittest.main()