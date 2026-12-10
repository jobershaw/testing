import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


class StandaloneScriptsTest(unittest.TestCase):
    def test_scripts_run_independently_and_print_a_result(self):
        scripts = {
            "add_numbers.py": "5\n",
            "say_hello.py": "Hello, world!\n",
        }
        for filename, expected_output in scripts.items():
            with self.subTest(script=filename), tempfile.TemporaryDirectory() as directory:
                script = Path(shutil.copyfile(REPOSITORY_ROOT / filename, Path(directory) / filename))
                result = subprocess.run(
                    [sys.executable, "-I", script.name],
                    cwd=directory,
                    capture_output=True,
                    text=True,
                    timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stderr, "")
                self.assertEqual(result.stdout, expected_output)
