import pytest

def is_rainbow_color(color):
    rainbow_colors = [
        "red", "orange", "yellow", "green",
        "blue", "indigo", "violet"
    ]
    return color in rainbow_colors

@pytest.mark.parametrize("color, expected", [
    ("red", True),
    ("orange", True),
    ("yellow", True),
    ("green", True),
    ("blue", True),
    ("violet", True),
    ("black", False),
    ("white", False),
    ("pink", False),
    ("silver", False),
    ("brown", False)
])
def test_rainbow_color(color, expected):
    assert is_rainbow_color(color) == expected