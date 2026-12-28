"""Tests for the generator and the saved results. Run with: python3 -m unittest discover tests

ActSim is not needed. A test marked expectedFailure describes a known bug. Remove the mark together with the bug.
"""
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
CELLS = set(re.findall(r"defproc (\w+)", (ROOT / "cells.act").read_text()))


class Generator(unittest.TestCase):
    def test_gives_the_saved_files(self):
        for circuit, inputs in {"inv": 1, "nand2": 2, "nor2": 2, "c_elem2": 2}.items():
            with self.subTest(circuit), tempfile.TemporaryDirectory() as folder:
                subprocess.run([sys.executable, ROOT / "generate_test.py", circuit, str(inputs)], cwd=folder, check=True, capture_output=True)
                for kind in ("act", "script"):
                    name = f"test_{circuit}.{kind}"
                    self.assertEqual(pathlib.Path(folder, name).read_text(), (ROOT / name).read_text())


class Results(unittest.TestCase):
    def outputs(self, circuit):
        return re.findall(r"inst\.out: (\S)", (ROOT / "results" / f"{circuit}.out").read_text())

    def test_truth_tables(self):
        self.assertEqual(self.outputs("inv"), ["1", "0"])
        self.assertEqual(self.outputs("nand2"), ["1", "1", "1", "0"])
        self.assertEqual(self.outputs("nor2"), ["1", "0", "0", "0"])

    @unittest.expectedFailure
    def test_known_bug_c_element_keeps_its_value(self):
        # The inputs change one after the other, so 01 -> 10 passes through 11 and the output becomes X
        self.assertNotIn("X", self.outputs("c_elem2"))


class Makefile(unittest.TestCase):
    @unittest.expectedFailure
    def test_known_bug_every_circuit_exists(self):
        # The Makefile says c_elem, but in cells.act it is called c_elem2, so "make" stops there
        circuits = re.search(r"^CIRCUITS = (.*)$", (ROOT / "Makefile").read_text(), re.M).group(1).split()
        self.assertLessEqual(set(circuits), CELLS)


if __name__ == "__main__":
    unittest.main()
