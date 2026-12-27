import pytest

from sphinx_helpers import process_help_text


def test_process_help_text():
    pytest.importorskip("django")
    assert callable(process_help_text)
