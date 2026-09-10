import unittest

from chunker.splitter import chunk_text, split_sentences


class SentenceSplitTests(unittest.TestCase):
    def test_splits_terminators(self):
        self.assertEqual(split_sentences('One. Two! Three?'), ['One.', 'Two!', 'Three?'])

    def test_ignores_blank_text(self):
        self.assertEqual(split_sentences(' \n '), [])


class ChunkTextTests(unittest.TestCase):
    def test_packs_sentences_within_size(self):
        chunks = chunk_text('Alpha beta. Gamma delta. Epsilon zeta.', size=30, overlap=5)
        self.assertGreaterEqual(len(chunks), 2)
        self.assertTrue(all(len(chunk) <= 30 for chunk in chunks))

    def test_adds_word_boundary_overlap(self):
        text = 'Alpha beta gamma. Delta epsilon zeta.'
        chunks = chunk_text(text, size=30, overlap=8)
        self.assertEqual(len(chunks), 2)
        self.assertTrue(chunks[1].startswith('gamma.'))

    def test_hard_splits_long_sentence(self):
        text = 'word ' * 30
        chunks = chunk_text(text.strip(), size=20, overlap=4)
        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(len(chunk) <= 20 for chunk in chunks))

    def test_empty_text(self):
        self.assertEqual(chunk_text('', size=20, overlap=2), [])

    def test_rejects_bad_size(self):
        with self.assertRaises(ValueError):
            chunk_text('text', size=0, overlap=0)

    def test_rejects_bad_overlap(self):
        with self.assertRaises(ValueError):
            chunk_text('text', size=10, overlap=10)


if __name__ == '__main__':
    unittest.main()
