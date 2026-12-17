
import pytest
import performers


def make_list():
    performer_list = []
    performers.add_performer(
        performer_list,
        "Joes band",
        "Rock",
        "joe@joe.com"
    )
    return performer_list



def test_add_gives_next_id():
    performer_list = make_list()

    new = performers.add_performer(
        performer_list,
        "Joes band",
        "Rock",
        "joe@joe.com"
    )

    assert new["id"] == 2



def test_blank_name_rejected():
    with pytest.raises(ValueError):
        performers.add_performer([], "", "Rock", "joe@joe.com")



def test_update_only_changes_filled_fields():
    performer_list = make_list()

    performers.update_performer(
        performer_list, 1, "", "Classical", ""
    )

    assert performer_list[0]["genre"] == "Classical"
    assert performer_list[0]["name"] == "Joes band"



def test_update_missing_performer():
    with pytest.raises(ValueError):
        performers.update_performer([], 9, "", "Classical", "")



def test_delete():
    performer_list = make_list()

    performers.delete_performer(performer_list, 1)

    assert performer_list == []



def test_delete_missing_performer():
    with pytest.raises(ValueError):
        performers.delete_performer([], 9)