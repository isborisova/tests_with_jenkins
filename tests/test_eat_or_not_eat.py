import pytest

def is_eat(food):
    good_food = [
        "apple", "meat", "salad", "potato", "banana", "strawberry",
        "blueberry", "pumpkin", "fish"
    ]
    return food in good_food

@pytest.mark.parametrize("food, expected", [
    ("apple", True),
    ("meat", True),
    ("pumpkin", True),
    ("potato", True),
    ("banana", True),
    ("fish", True),
    ("black", False),
    ("cat", False),
    ("ball", False),
    ("bottle", False),
    ("owl", False)
])
def test_is_eat(food, expected):
    assert is_eat(food) == expected