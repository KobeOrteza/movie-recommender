import contextlib
import io
import runpy
import sys
import unittest
from pathlib import Path
from unittest import mock


class Tests(unittest.TestCase):
    def test_project(self):
        script = str(Path(__file__).with_name("main.py"))
        with mock.patch.object(sys, "argv", [script]), contextlib.redirect_stdout(io.StringIO()):
            g = runpy.run_path(script)
        titles = [t for t, _ in g['recommend'](g['np'].array([5, 0, 0, 1, 0, 0], float))]
        self.assertEqual(set(titles), {'Robot Dawn', 'Star Voyage'})


if __name__ == "__main__":
    unittest.main()
