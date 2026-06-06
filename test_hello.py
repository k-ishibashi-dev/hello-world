from hello import greet, greet_multiple


def test_greet_default():
    assert greet() == "Hello, World!"


def test_greet_with_name():
    assert greet("Alice") == "Hello, Alice!"


def test_greet_with_japanese():
    assert greet("世界") == "Hello, 世界!"


def test_greet_multiple():
    result = greet_multiple(["Alice", "Bob"])
    assert result == ["Hello, Alice!", "Hello, Bob!"]


def test_greet_multiple_empty():
    assert greet_multiple([]) == []
