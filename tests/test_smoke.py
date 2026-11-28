"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import secretmap


def test_version_is_set() -> None:
    assert secretmap.__version__
