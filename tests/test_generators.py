import unittest
from generators.factory import GeneratorFactory

class TestGenerators(unittest.TestCase):
    def test_generator_creation(self):
        # Test the creation of a generator using the factory
        config = {
            "name": "test_integer",
            "type": "integer",
            "min": 1,
            "max": 100
        }
        generator = GeneratorFactory.create(config, {})
        self.assertIsNotNone(generator)
        self.assertTrue(callable(generator))

    def test_integer_generator(self):
        # Test the integer generator
        config = {
            "name": "test_integer",
            "type": "integer",
            "min": 1,
            "max": 100
        }
        generator = GeneratorFactory.create(config, {})
        generated_values = [generator() for _ in range(10)]
        self.assertTrue(all(1 <= value <= 100 for value in generated_values))

    def test_string_generator(self):
        # Test the string generator
        config = {
            "name": "test_string",
            "type": "string",
            "length": 5
        }
        generator = GeneratorFactory.create(config, {})
        generated_values = [generator() for _ in range(10)]
        self.assertTrue(all(len(value) == 5 for value in generated_values))

if __name__ == "__main__":
    unittest.main()