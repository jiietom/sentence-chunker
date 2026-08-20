import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from chunker.cli import main


class CliTests(unittest.TestCase):
    def test_json_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'notes.txt'
            path.write_text('Alpha beta. Gamma delta. Epsilon zeta.', encoding='utf-8')
            out = io.StringIO()
            with redirect_stdout(out):
                code = main([str(path), '--size', '30', '--overlap', '5', '--json'])
            self.assertEqual(code, 0)
            payload = json.loads(out.getvalue())
            self.assertEqual(payload['count'], len(payload['chunks']))
            self.assertTrue(payload['chunks'])

    def test_missing_file(self):
        err = io.StringIO()
        with redirect_stderr(err):
            code = main(['/no/such/notes.txt'])
        self.assertEqual(code, 2)
        self.assertIn('chunker:', err.getvalue())

    def test_stats_reports_totals(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'notes.txt'
            path.write_text('Alpha. Beta.', encoding='utf-8')
            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main([str(path), '--size', '20', '--overlap', '2', '--stats'])
            self.assertEqual(code, 0)
            self.assertIn('chunks=', err.getvalue())


if __name__ == '__main__':
    unittest.main()
