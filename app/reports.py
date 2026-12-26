"""Test code with a deliberate mistake. Do not use."""
import os

REPORT_DIR = "/srv/reports"


def read_report(name):
    path = os.path.join(REPORT_DIR, name)
    with open(path, "rb") as f:
        return f.read()
