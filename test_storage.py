import storage


def test_save_then_load(tmp_path):
    path = tmp_path / "data.json"

    storage.save(path, [{"id": 1}])

    assert storage.load(path) == [{"id": 1}]



def test_missing_file_loads_empty(tmp_path):
    assert storage.load(tmp_path / "none.json") == []