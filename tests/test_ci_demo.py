import unittest

class TestCIDemo(unittest.TestCase):
    def test_temporary_failure(self):
        self.assertEqual(1, 1)

if __name__ == "__main__":
    unittest.main()
