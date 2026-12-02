"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import docstich


def test_version_is_set() -> None:
    assert docstich.__version__
