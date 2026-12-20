"""Smoke test: the package imports and exposes a version."""

import dynamicpipelay


def test_package_imports():
    assert dynamicpipelay.__version__
