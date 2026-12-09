import unittest

from chunker.splitter import chunk_text


class EmptyInputTests(unittest.TestCase):
    def test_empty_string_returns_empty_list(self):
        self.assertEqual(chunk_text('', size=20, overlap=5), [])

    def test_whitespace_only_returns_empty_list(self):
        self.assertEqual(chunk_text(' \n\t ', size=20, overlap=5), [])


if __name__ == '__main__':
    unittest.main()
