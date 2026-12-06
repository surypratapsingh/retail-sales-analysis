"""run_queries.py must stop with a clear message when data/retail.db is missing, and must not create it."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SQL = Path(__file__).resolve().parent.parent / "sql"


class MissingDatabase(unittest.TestCase):
    def test_exits_with_message_and_creates_no_database(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "sql").mkdir()
            for name in ["run_queries.py", "queries.sql", "sql_page.html"]:
                shutil.copy(SQL / name, Path(tmp) / "sql" / name)
            run = subprocess.run([sys.executable, str(Path(tmp) / "sql" / "run_queries.py")],
                                 capture_output=True, text=True)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn("retail_analysis.ipynb", run.stderr)
            self.assertNotIn("Traceback", run.stderr)
            self.assertFalse((Path(tmp) / "data").exists())


if __name__ == "__main__":
    unittest.main()
