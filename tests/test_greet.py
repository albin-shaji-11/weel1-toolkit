from week1_toolkit.greet import farewell, greet


def test_greet_default():
    assert greet("Ada") == "Hello, Ada! Welcome to AI Engineering."


def test_greet_excited_is_uppercase():
    assert greet("Ada", excited=True).isupper()


def test_farewell_contains_name():
    assert "Ada" in farewell("Ada")
