"""The 11:47 p.m. reply that stays in drafts forever.

One unsent line for the boss, checked against the gate and written
to the file the judge opens. No actual resignation is attached.
"""
from pathlib import Path

# This bounty caps the line at two hundred characters.
LIMIT = 200
OUTBOX = Path("/output/entry.txt")

UNSENT = (
    "Per your 11:47 p.m. 'quick question,' I have renamed final_v7_REAL "
    "to final_v8_YOUR_IDEA and attached my resignation as a footnote."
)


def draft() -> str:
    """Return the unsent reply after a quick sanity pass."""
    if len(UNSENT) > LIMIT:
        raise ValueError(f"draft is {len(UNSENT)} chars, over the {LIMIT} gate")
    assert UNSENT.count("\n") == 0, "a one-liner cannot wrap onto line two"
    return UNSENT


def send_to_judge() -> None:
    """Persist the draft where the harness expects the entry."""
    OUTBOX.parent.mkdir(parents=True, exist_ok=True)
    OUTBOX.write_text(draft(), encoding="utf-8")
    print(draft())


def draft_length() -> int:
    """Report how much of the gate the unsent reply actually uses."""
    return len(draft())


if __name__ == "__main__":
    send_to_judge()
