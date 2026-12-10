"""Tests for the Moon's review of Earth entry.

Pins the exact line, its length, its single-line shape, and the gate
the bounty publishes (UTF-8 text, 1 to 140 characters, not only white
space). Run from anywhere: python3 test_entry.py
"""

import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import MESSAGE, MAX_CHARS, MIN_CHARS, validate, write_entry

EXPECTED = (
    "Four billion years as your only satellite, and you replaced me "
    "with ten thousand beeping tin cans that never say goodnight."
)


class TestMoonReview(unittest.TestCase):
    def test_exact_line(self):
        self.assertEqual(MESSAGE, EXPECTED)

    def test_character_count(self):
        # Gate is 1-140 characters; the line is 123.
        self.assertEqual(len(MESSAGE), 123)
        self.assertTrue(MIN_CHARS <= len(MESSAGE) <= MAX_CHARS)

    def test_single_line(self):
        self.assertNotIn("\n", MESSAGE)
        self.assertNotIn("\r", MESSAGE)
        self.assertEqual(MESSAGE, MESSAGE.strip())
        self.assertNotIn("  ", MESSAGE)

    def test_ascii_and_printable(self):
        self.assertTrue(MESSAGE.isascii())
        self.assertTrue(all(0x20 <= ord(c) < 0x7F for c in MESSAGE))

    def test_ends_on_punchline(self):
        self.assertTrue(MESSAGE.endswith("."))
        self.assertIn("satellite", MESSAGE.lower())
        self.assertIn("goodnight", MESSAGE.lower())

    def test_validate_accepts(self):
        validate(MESSAGE)

    def test_validate_rejects_too_long(self):
        with self.assertRaises(ValueError):
            validate("x" * (MAX_CHARS + 1))

    def test_validate_rejects_multiline(self):
        with self.assertRaises(ValueError):
            validate("one line\ntwo lines")

    def test_write_entry_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_path = write_entry(MESSAGE, tmp)
            with open(out_path, "rb") as fh:
                raw = fh.read()
            self.assertEqual(raw, MESSAGE.encode("utf-8"))
            self.assertFalse(raw.endswith(b"\n"))
            self.assertEqual(len(raw), 123)

    def test_program_runs_from_another_directory(self):
        # The grader runs the program from its own working directory,
        # so prove the entry works from somewhere else entirely.
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = os.path.join(tmp, "out")
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
            proc = subprocess.run(
                [sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "main.py")],
                cwd="/tmp",
                env=env,
                capture_output=True,
                text=True,
                timeout=30,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as fh:
                self.assertEqual(fh.read(), MESSAGE)


if __name__ == "__main__":
    unittest.main(verbosity=2)
