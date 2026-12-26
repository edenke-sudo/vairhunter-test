"""Test code with a deliberate mistake. Do not use."""
import os

AVATAR_DIR = "/srv/avatars"


def load_avatar(filename):
    target = os.path.join(AVATAR_DIR, filename)
    with open(target, "rb") as f:
        return f.read()
