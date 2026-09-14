def test_package_imports() -> None:
    import __PROJECT_SLUG__

    assert __PROJECT_SLUG__.__doc__
