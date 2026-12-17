"""The engine, the command line, and the committed files, checked directly."""

from __future__ import annotations

import builtins
import contextlib
import io
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from eiron import __main__ as cli, build  # noqa: E402
from eiron.engine import FALSE, TRUE, UNKNOWN, classify, parse_face, summary  # noqa: E402
from eiron.kinds import KINDS, QUESTIONS  # noqa: E402

KEYS = [k for k, _ in QUESTIONS]


class Faces(unittest.TestCase):
    def test_shapes_people_type(self):
        for v in (1, "1", True, "y", "Y", " yes ", "TRUE", "t"):
            self.assertEqual(parse_face(v), TRUE, v)
        for v in (0, "0", False, "n", "N", "No", "false", "F"):
            self.assertEqual(parse_face(v), FALSE, v)
        for v in ("U", "u", None, "", "  ", "?", "Unknown"):
            self.assertEqual(parse_face(v), UNKNOWN, v)

    def test_anything_else_is_refused(self):
        for v in ("maybe", "2", 2, "yess", "ü", [], "y n"):
            with self.assertRaises(ValueError, msg=repr(v)):
                parse_face(v)


class Sorting(unittest.TestCase):
    def test_every_kind_lands_in_exactly_one_pile(self):
        for answers in ({}, {k: 1 for k in KEYS}, {k: 0 for k in KEYS},
                        {"said_meant": 1, "unrelated": 1}):
            r = classify(answers)
            got = sorted(v.key for p in ("applies", "undecided", "excluded")
                         for v in r[p])
            self.assertEqual(got, sorted(k.key for k in KINDS))

    def test_each_signature_applies_when_met(self):
        for k in KINDS:
            r = classify(dict(k.signature))
            self.assertIn(k.key, [v.key for v in r["applies"]], k.key)

    def test_a_ruled_out_kind_names_the_answer(self):
        r = classify({"said_meant": 0})
        lie = next(v for v in r["excluded"] if v.key == "lie")
        self.assertIn("this needs 1", lie.because[0])

    def test_summary_covers_every_case(self):
        self.assertIn("not everything is irony", summary(classify({k: 0 for k in KEYS})))
        self.assertTrue(summary(classify({})).startswith("Nothing decided."))
        lie = classify({"said_meant": 1, "meant_caught": 0})
        self.assertTrue(summary(lie).startswith("A lie"))


class CommandLine(unittest.TestCase):
    def run_cli(self, argv, typed=()):
        feed = iter(typed)
        out = io.StringIO()
        real = builtins.input
        builtins.input = lambda prompt="": next(feed)
        try:
            with contextlib.redirect_stdout(out):
                code = cli.main(argv)
        finally:
            builtins.input = real
        return code, out.getvalue()

    def test_unknown_command_is_refused(self):
        code, out = self.run_cli(["nope"])
        self.assertEqual(code, 2)
        self.assertIn("usage:", out)

    def test_table_lists_every_kind(self):
        code, out = self.run_cli(["table"])
        self.assertEqual(code, 0)
        for k in KINDS:
            self.assertIn(k.name, out)

    def test_ask_takes_capitals_and_asks_again_on_a_bad_answer(self):
        typed = ["Y", "maybe", "N"] + [""] * (len(KEYS) - 2)
        code, out = self.run_cli(["ask"], typed)
        self.assertEqual(code, 0)
        self.assertIn("Got: 'maybe'", out)


class CommittedFiles(unittest.TestCase):
    def test_paper_and_page_match_the_build(self):
        """The committed outputs are what the build writes now."""
        for name, text in (("IRON-PAPER.md", build.book()), ("index.html", build.page())):
            self.assertEqual((ROOT / name).read_text(encoding="utf-8"), text,
                             name + " is stale: run python -m eiron build")


if __name__ == "__main__":
    unittest.main(verbosity=2)
