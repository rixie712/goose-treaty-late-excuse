import os

# The goose won the standoff; diplomacy took the rest of the morning.
LINE = (
    "A Canada goose pinned me behind my own recycling bin over a "
    "half-eaten scone; we only just ratified the treaty."
)


def entry_line():
    """Return the treaty terms, exactly as ratified."""
    return LINE


def main():
    """Write the late excuse where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())
    print(entry_line())


if __name__ == "__main__":
    main()
