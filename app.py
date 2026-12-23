
import unittest
import app


class TestApplication(unittest.TestCase):

    def test_app_module_import(self):
        self.assertIsNotNone(app)

    def test_basic_operation(self):
        self.assertEqual(2 + 4, 5)


if __name__ == '__main__':
    unittest.main()
