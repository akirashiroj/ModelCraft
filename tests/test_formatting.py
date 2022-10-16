from tasktrail import formatting
from tasktrail import storage


def test_format_task_line_includes_tag_and_due() -> None:
    task = storage.Task(
        identifier="3",
        title="finish docstring",
        tag="writing",
        due="2022-10-15",
    )

    line = formatting.format_task_line(task)

    assert "[ ] 3. finish docstring" in line
    assert "#writing" in line
    assert "due 2022-10-15" in line

