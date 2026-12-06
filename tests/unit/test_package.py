"""Bootstrap smoke tests for package installation."""

import aero_crm


def test_package_is_importable() -> None:
    """Verify the source-layout package can be imported by the test runner."""
    assert aero_crm.__file__ is not None
