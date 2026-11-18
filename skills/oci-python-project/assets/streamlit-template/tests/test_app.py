from pathlib import Path

from streamlit.testing.v1 import AppTest

import __PROJECT_SLUG__


def test_dashboard_renders() -> None:
    application = Path(__PROJECT_SLUG__.__file__).with_name("app.py")
    page = AppTest.from_file(str(application)).run()
    assert not page.exception
    assert page.title[0].value == "__PROJECT_NAME__"
    assert page.success[0].value == "Ready"
