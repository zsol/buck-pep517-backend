import unittest

class TestWheel(unittest.TestCase):
    def test_hello(self):
        from example import hello
        self.assertEqual(hello(), "Hello from Buck-built package!")
    
    def test_main(self):
        from example.main import main
        main()

if __name__ == "__main__":
    unittest.main()