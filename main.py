"""A bug-report subject line where the reporter is plainly the bug.

Filed at 2 a.m., presumably by the same hand that clicked the button
labelled exactly what it did.
"""

from pathlib import Path

SUBJECT = (
    "Bug: the app deleted all my notes after I clicked "
    "'Delete all notes' twice, just to check whether it really would"
)


def file_report() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(SUBJECT.encode("utf-8"))


if __name__ == "__main__":
    file_report()
