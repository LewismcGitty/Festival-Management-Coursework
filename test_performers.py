import pytest
from performers import add_performer


def test_add_single_performer():
    performers = []
    added = add_performer(performers, "Joe", "Jazz", "Joey@joe.com")

    assert len(performers) == 1
    assert added == {
        "id": 1,
        "name": "Joe",
        "genre": "Jazz",
        "contact": "Joey@joe.com"
    }


def test_add_multiple_performers():
    performers = []
    p1 = add_performer(performers, "Joe joe", "Jazz", "a@test.com")
    p2 = add_performer(performers, "Boe boe", "Classical", "b@test.com")

    assert len(performers) == 2
    assert p1["id"] == 1
    assert p2["id"] == 2


def test_missing_details_raises_error():
    performers = []

    with pytest.raises(ValueError):
        add_performer(performers, "", "Rock", "rock@rocky.com")

    with pytest.raises(ValueError):
        add_performer(performers, "Mango", "", "mango@fruit.com")

    with pytest.raises(ValueError):
        add_performer(performers, "Jar", "Baroque", "")

    assert performers == []
