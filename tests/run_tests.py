# Databricks notebook source
# MAGIC %md
# MAGIC # Run the unit tests inside Databricks
# MAGIC
# MAGIC Runs every test in the `tests/` folder with pytest, the same tests GitHub Actions runs.

# COMMAND ----------

# MAGIC %pip install pytest

# COMMAND ----------

# Start a fresh Python process, so the tests always import the latest
# version of src/transforms.py (not a copy cached from an earlier run).
dbutils.library.restartPython()

# COMMAND ----------

import os
import sys

import pytest

# This notebook lives in tests/. Move up to the repository root so pytest
# finds pyproject.toml (which tells it where src/ is) and every test file.
# (The check makes re-running this cell safe.)
if os.path.basename(os.getcwd()) == "tests":
    os.chdir("..")
print("Running tests from", os.getcwd())
sys.dont_write_bytecode = True  # do not leave __pycache__ folders in the Git folder

exit_code = pytest.main([".", "-v", "-p", "no:cacheprovider"])
assert exit_code == 0, "Some tests failed. Scroll up to see which ones."
