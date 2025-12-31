# Make the repository's `src` package importable when running tests in this folder.
# This keeps tests simple for beginners who run `pytest` from the project root.
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
