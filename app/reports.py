"""Test code with a deliberate mistake. Do not use."""
import os

REPORT_DIR = "/srv/reports"


def read_report(name):
    path = os.path.realpath(os.path.join(REPORT_DIR, name))
    if os.path.commonpath([path, os.path.realpath(REPORT_DIR)]) != os.path.realpath(REPORT_DIR):
        raise ValueError("report is outside the report folder")
    with open(path, "rb") as f:
        return f.read()
