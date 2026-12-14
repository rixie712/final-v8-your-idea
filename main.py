import os

# The reply typed at 11:47 p.m. and, wisely, never sent.
LINE = (
    "Per your 11:47 p.m. 'quick question,' I have renamed "
    "final_v7_REAL to final_v8_YOUR_IDEA and attached my "
    "resignation as a footnote."
)


GATE = 200  # competition character limit; the unsent reply must fit


def entry_line():
    """Return the one line, exactly as it goes to the judge."""
    assert len(LINE) <= GATE, f"line is {len(LINE)} chars, gate is {GATE}"
    return LINE


def main():
    """Write the line where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())
    print(entry_line())


if __name__ == "__main__":
    main()
