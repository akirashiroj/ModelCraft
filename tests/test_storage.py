from pathlib import Path

from tasktrail import storage


def test_roundtrip_tasks(tmp_path: Path) -> None:
    path = tmp_path / "tasks.json"
    tasks = [
        storage.Task(identifier="1", title="first"),
        storage.Task(identifier="2", title="second", tag="home", due="2022-09-20"),
    ]

    storage.save_tasks(tasks, path=path)
    loaded = storage.load_tasks(path=path)

    assert [t.title for t in loaded] == ["first", "second"]
    assert loaded[1].tag == "home"
    assert loaded[1].due == "2022-09-20"


def test_next_identifier_simple_sequence() -> None:
    tasks = [
        storage.Task(identifier="1", title="one"),
        storage.Task(identifier="2", title="two"),
    ]

    assert storage.next_identifier(tasks) == "3"

