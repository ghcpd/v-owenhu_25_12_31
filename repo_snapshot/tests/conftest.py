"""Pytest helper to ensure the repository root is on sys.path for test collection.

This is a minimal, non-invasive fix so beginners can run `pytest` from the repo
root without needing to set PYTHONPATH. It does not change package behavior.
"""
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(__file__))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)
