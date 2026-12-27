
import unittest
from io import StringIO
from contextlib import redirect_stdout

from opensecai.main import main


class TestOpenSecAI(unittest.TestCase):
   
    def test_main_is_callable(self):
        self.assertTrue(callable(main))

    def test_main_output(self):
        output = StringIO()

        with redirect_stdout(output):
            main()

        result = output.getvalue()

        self.assertIn("OpenSecAI", result)
        self.assertIn("AI Assistant and Agent Platform", result)
        self.assertIn("Development environment is ready.", result)


if __name__ == "__main__":
    unittest.main()

